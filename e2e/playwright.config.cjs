const { defineConfig } = require("@playwright/test");

/**
 * Cada recorrido se corre en una invocación separada de Playwright (ver el job
 * `integration-smoke`). Con una carpeta de salida fija, cada corrida pisaba el
 * informe de la anterior y la evidencia publicada terminaba mostrando solo el
 * último recorrido. `STAYHUB_E2E_ETIQUETA` le da a cada una su propio
 * subdirectorio, de modo que el artefacto conserve los 14 recorridos.
 */
const etiqueta = (process.env.STAYHUB_E2E_ETIQUETA || "general")
  .toLowerCase()
  .replace(/[^a-z0-9]+/g, "-")
  .replace(/^-+|-+$/g, "") || "general";

const carpetaInforme = `playwright-report/${etiqueta}`;
const carpetaResultados = `test-results/${etiqueta}`;

module.exports = defineConfig({
  testDir: "./tests",
  fullyParallel: false,
  workers: 1,
  retries: process.env.CI ? 1 : 0,
  timeout: 60_000,
  expect: { timeout: 15_000 },
  outputDir: carpetaResultados,
  reporter: process.env.CI
    ? [["line"],
       ["html", { outputFolder: carpetaInforme, open: "never" }],
       ["junit", { outputFile: `${carpetaResultados}/e2e-junit.xml` }]]
    : [["list"], ["html", { outputFolder: carpetaInforme, open: "never" }]],
  use: {
    baseURL: `${process.env.STAYHUB_BASE_URL || "https://localhost:8443/StayHub"}/`.replace(/\/\/+$/, "/"),
    ignoreHTTPSErrors: true,
    extraHTTPHeaders: { Accept: "application/json" },
    trace: "retain-on-failure"
  }
});
