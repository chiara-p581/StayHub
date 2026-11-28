# Informe de ejecución de pruebas — KAN-70

Fecha de corte documental: **28 de noviembre de 2026**

Rama evaluada: `development`

Commit evaluado en la última corrida completa verde: `fda3d2960a21948e0850c39948380c6eac1c59b0` (`development`, CI #159, 28/11/2026). El run ejecutó el commit `001d4e4b5a0821883bd4670219836af9ce95daa8` de `fix/kan108-ci-runner`; el PR #110 se integró en development con el mismo árbol de archivos.

Ejecución de referencia completa: [StayHub CI #159](https://github.com/chiara-p581/StayHub/actions/runs/46190513825)

Resultado general de la referencia: **APROBADO** (10 de 10 trabajos de #159 finalizaron correctamente, incluidos Backend Java/SonarCloud, Integración Docker/E2E, ZAP autenticado, carga k6, contratos, frontend, accesibilidad, dependencias y escaneo de secretos).

La falla de la corrida programada [#155](https://github.com/chiara-p581/StayHub/actions/runs/45212701006) quedó resuelta al fijar un runner compatible con Playwright. La corrección se validó en #159: Chromium instaló correctamente y las pruebas responsive/accesibilidad y Lighthouse finalizaron bien.

## Resumen ejecutivo

| Nivel o control | Ejecutadas | Aprobadas | Fallidas | Bloqueadas | Resultado |
| --- | ---: | ---: | ---: | ---: | --- |
| Backend Java (JUnit) | 819 en #151; job Backend Java aprobado en #159 | Suite completa sin fallos en la última corrida | 0 | 0 | Aprobado |
| Integración Java (PostgreSQL y Artemis) | 19 en #151; job Backend Java aprobado en #159 | Suite completa sin fallos en la última corrida | 0 | 0 | Aprobado |
| Frontend (Node) | 26 en #151; job Frontend aprobado en #159 | Suite completa sin fallos en la última corrida | 0 | 0 | Aprobado |
| Newman REST, Canales y SOAP + E2E críticos | Jobs Docker/E2E aprobados en #159 | Integración y recorridos completados | 0 | 0 | Aprobado |
| Responsive y accesibilidad (Playwright) | 209 en #151; job y Chromium aprobados en #159 | Responsive, WCAG 2.2 AA y Lighthouse completados | 0 | 0 | Aprobado |
| Carga k6: 50 usuarios durante 5 minutos | métricas detalladas de #151; job de carga aprobado en #159 | p95 8,64 ms y errores HTTP 0% en #151 | 0 | 0 | Aprobado |
| OWASP ZAP autenticado | 135 PASS / 8 WARN en #151; job ZAP aprobado en #159 | 0 FAIL en el reporte detallado de #151 | 0 | 0 | Aprobado con advertencias registradas |

No hubo fallos ni bloqueos en la corrida de referencia #159. Las cantidades detalladas de JUnit, integración, frontend, k6 y ZAP corresponden a la ejecución #151 cuando se indica explícitamente; #159 confirma el estado verde actual de cada job, y sus artefactos conservan la evidencia propia del run. Los estados Jira de KAN-83, KAN-91 y KAN-92 son Finalizada.

## Calidad del código y cobertura

| Indicador | Resultado | Umbral | Estado |
| --- | ---: | ---: | --- |
| Líneas de negocio cubiertas por JaCoCo | 98,3% (1406/1431) | 80% | Aprobado |
| Ramas de negocio cubiertas por JaCoCo | 90,5% (730/807) | 70% | Aprobado |
| Mutation score PIT | 96% (986/1030 mutaciones eliminadas; 98% test strength) | 60% | Aprobado |
| SonarCloud Quality Gate | PASSED | PASSED | Aprobado |
| Vulnerabilidades de dependencias OSV | 0 | 0 críticas/altas abiertas | Aprobado |
| Auditorías npm | 0 vulnerabilidades | 0 críticas/altas abiertas | Aprobado |
| Secretos detectados por Gitleaks | 0 | 0 | Aprobado |

El alcance obligatorio de JaCoCo corresponde a las capas de negocio `service` y `model`, más el carrito de Reservas. La cobertura global del repositorio es informativa y no sustituye esta medición. El detalle de alcance y exclusiones está en [COBERTURA_JACOCO.md](../COBERTURA_JACOCO.md) y [MUTATION_TESTING_PIT.md](../MUTATION_TESTING_PIT.md).

## Responsabilidades de QA y casos

Chiara Prevosti es la QA responsable/coordinadora (KAN-74). La matriz distribuye la ejecución por el responsable funcional vigente de cada HU en Jira al 28/11/2026: Reservas y Carrito — Magali Alfie; Hoteles — Agostina Bernard; Pagos e Usuarios — Matil Ameijeiras; Overbooking, Notificaciones y correo — Delfina; Inventario — Sabrina Apuntes; Canales Externos — Chiara Prevosti. Esta asignación distribuye la ejecución y revisión; no implica que cada integrante haya realizado personalmente todas las pruebas registradas en el corte histórico del 29/10.

## Rendimiento

La prueba reproducible de [KAN-98](../tickets/KAN-98-PRUEBA-CARGA.md) sostuvo 50 usuarios virtuales durante 5 minutos y completó 7450 iteraciones.

| Indicador | Resultado #151 | Umbral |
| --- | ---: | ---: |
| Duración / concurrencia | 5 min / 50 VU | 50 VU durante 5 min |
| p95 global publicado | 8,64 ms | < 500 ms |
| Error HTTP | 0,000% | < 1% |

La corrida #151 satisface los umbrales de p95 menor a 500 ms y errores menores a 1%. El job k6 también finalizó correctamente en #159; el detalle de sus métricas está en el artefacto de ese run.

La evidencia detallada de carga se conserva en los artefactos inmutables de GitHub Actions; no se extrapolan las cifras de #151 a la corrida #159.

## Seguridad dinámica

- ZAP autenticado recorrió los roles Huésped y Administrador con MFA en #151; el job volvió a aprobar en #159.
- Alertas High: **0**.
- Grupos Medium: **6**, con 8 instancias únicas, todas revisadas y tratadas o justificadas.
- Hallazgos Medium sin revisar: **0**.
- Informe técnico: [INFORME_ZAP_KAN_99.md](../seguridad/INFORME_ZAP_KAN_99.md).
- Matriz completa SEC01–SEC13: [MATRIZ_SEC.md](MATRIZ_SEC.md).

## Artefactos verificables

Los artefactos se conservan 14 días; el código, las configuraciones y los comandos de reproducción permanecen versionados.

| Evidencia | Artefacto de la ejecución #159 |
| --- | --- |
| Backend, JaCoCo, PIT y Sonar | [backend-evidence](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281164957) |
| Frontend | [frontend-evidence](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281665517) |
| Contratos REST y colecciones | [api-contracts](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281670572) |
| Integración Docker REST/SOAP/mocks | [integration-evidence](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281249306) |
| Mock SOAP PMS | [pms-mock](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281620722) |
| E2E | [e2e-evidence](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281179928) |
| Accesibilidad y Lighthouse | [ui-accesibilidad-evidence](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281532171) |
| OWASP ZAP autenticado | [zap-authenticated-evidence](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15280614985) |
| SCA y SBOM | [security-evidence](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281223640) |
| Escaneo de secretos | [secrets-evidence](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15280773711) |
| Carga k6 | [load-test-evidence](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281244408) |

## Reproducción

Desde la raíz del repositorio:

```powershell
mvn -f proyecto/pom.xml clean verify
cd proyecto/ui-security
npm ci
npm test
```

La integración completa y los recorridos desplegados se reproducen con el workflow `StayHub CI`. La carga local se ejecuta según [performance/README.md](../../performance/README.md).

## Conclusión

La versión integrada en `development @ fda3d296` tiene CI #159 verde en sus 10 jobs y Quality Gate Passed. Las métricas numéricas que se citan como #151 están identificadas por separado y no se presentan como métricas nuevas de #159. Los seis escenarios de Reservas y las dos referencias de Carrito corregidas se vinculan con los tests del backend en #159. Los otros 40 casos conservan su evidencia histórica del 29/10/2026, sin SHA registrado, y permanecen identificados como tales en la matriz. El tag de entrega `v1.0-testing` no existe en el repositorio y la fecha límite original ya pasó; por eso no se declara cumplido ese requisito retrospectivamente.
