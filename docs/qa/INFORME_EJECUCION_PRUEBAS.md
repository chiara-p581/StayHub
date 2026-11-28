# Informe de ejecución de pruebas — KAN-70

Fecha de corte documental: **28 de noviembre de 2026**

Rama evaluada: `development`

Commit evaluado en la última corrida completa verde: `3798e77864871dc0995883732db0ecd1da383a7d` (`development`, CI #151, 16/11/2026)

Ejecución de referencia completa: [StayHub CI #151](https://github.com/chiara-p581/StayHub/actions/runs/43878784436)

Resultado general de la referencia: **APROBADO** (todos los trabajos de #151 finalizaron correctamente).

La corrida programada posterior [#155](https://github.com/chiara-p581/StayHub/actions/runs/45212701006), también sobre el mismo SHA, quedó fallida únicamente en Responsive y accesibilidad: Playwright 1.56.1 no instala Chromium en `ubuntu26.04-x64`, y el resumen secundario falla al no recibir resultados. Backend, Docker, E2E, k6, ZAP, contratos, dependencias y secretos sí finalizaron bien. Se informa como incompatibilidad del runner, no como resultado verde ni como defecto funcional de StayHub.

## Resumen ejecutivo

| Nivel o control | Ejecutadas | Aprobadas | Fallidas | Bloqueadas | Resultado |
| --- | ---: | ---: | ---: | ---: | --- |
| Backend Java (JUnit) | 819 | 819 | 0 | 0 | Aprobado |
| Integración Java (PostgreSQL y Artemis) | 19 | 19 | 0 | 0 | Aprobado |
| Frontend (Node) | 26 | 26 | 0 | 0 | Aprobado |
| Newman REST, Canales y SOAP + E2E críticos | Todos los jobs completados | 0 fallos reportados | 0 | 0 | Aprobado |
| Responsive y accesibilidad (Playwright) | 209 | 209 | 0 | 0 | Aprobado en #151 |
| Carga k6: 50 usuarios durante 5 minutos | 50 VU / 5 min | p95 8,64 ms; HTTP errors 0% | 0 | 0 | Aprobado |
| OWASP ZAP autenticado | 135 PASS | 0 FAIL; 8 WARN | 0 | 0 | Aprobado con advertencias registradas |

No hubo fallos ni bloqueos en la corrida de referencia #151. Los estados Jira actuales de las brechas KAN-83, KAN-91 y KAN-92 son Finalizada; la corrida Docker incluyó pruebas de PostgreSQL/Artemis y escenarios de reinicio/reentrega. Los riesgos que persisten se describen en [REGISTRO_DEFECTOS.md](REGISTRO_DEFECTOS.md).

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

La corrida #151 satisface los umbrales de p95 menor a 500 ms y errores menores a 1%. El detalle queda en el artefacto de carga del run.

Durante la revisión se detectó que k6 podía ejecutar correctamente pero no escribir `k6-summary.md` ni `k6-summary.json` en el volumen del host. La causa era el usuario no privilegiado del contenedor. Esta rama concede permiso únicamente al directorio descartable `performance/reports`; la próxima ejecución conservará los resúmenes además del log. Los resultados de la ejecución de referencia siguen disponibles en el log inmutable de GitHub Actions.

## Seguridad dinámica

- ZAP autenticado recorrió los roles Huésped y Administrador con MFA.
- Alertas High: **0**.
- Grupos Medium: **6**, con 8 instancias únicas, todas revisadas y tratadas o justificadas.
- Hallazgos Medium sin revisar: **0**.
- Informe técnico: [INFORME_ZAP_KAN_99.md](../seguridad/INFORME_ZAP_KAN_99.md).
- Matriz completa SEC01–SEC13: [MATRIZ_SEC.md](MATRIZ_SEC.md).

## Artefactos verificables

Los artefactos se conservan 14 días; el código, las configuraciones y los comandos de reproducción permanecen versionados.

| Evidencia | Artefacto de la ejecución #151 |
| --- | --- |
| Backend, JaCoCo, PIT y Sonar | [backend-evidence](https://github.com/chiara-p581/StayHub/actions/runs/43878784436/artifacts/14230674038) |
| Frontend | [frontend-evidence](https://github.com/chiara-p581/StayHub/actions/runs/43878784436/artifacts/14229594501) |
| Contratos REST y colecciones | [api-contracts](https://github.com/chiara-p581/StayHub/actions/runs/43878784436/artifacts/14230354897) |
| Integración Docker REST/SOAP/mocks + E2E | [integration-evidence](https://github.com/chiara-p581/StayHub/actions/runs/43878784436/artifacts/14230684326) |
| Mock SOAP PMS | [pms-mock](https://github.com/chiara-p581/StayHub/actions/runs/43878784436/artifacts/14231167990) |
| E2E | [e2e-evidence](https://github.com/chiara-p581/StayHub/actions/runs/43878784436/artifacts/14232090974) |
| Accesibilidad y Lighthouse | [ui-accesibilidad-evidence](https://github.com/chiara-p581/StayHub/actions/runs/43878784436/artifacts/14231243631) |
| OWASP ZAP autenticado | [zap-authenticated-evidence](https://github.com/chiara-p581/StayHub/actions/runs/43878784436/artifacts/14231194114) |
| SCA y SBOM | [security-evidence](https://github.com/chiara-p581/StayHub/actions/runs/43878784436/artifacts/14231740372) |
| Escaneo de secretos | [secrets-evidence](https://github.com/chiara-p581/StayHub/actions/runs/43878784436/artifacts/14229954062) |
| Carga k6 | [load-test-evidence](https://github.com/chiara-p581/StayHub/actions/runs/43878784436/artifacts/14231057915) |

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

La versión `3798e77` cumple los umbrales medidos en #151 y sus jobs terminaron correctamente. Los seis escenarios de Reservas agregados para KAN-108 tienen pruebas automatizadas en esa corrida. Los 42 casos preexistentes conservan su evidencia de 29/10/2026 y se identifican en la matriz como históricos, ya que esa ejecución no guardó SHA. El intento posterior #155 queda informado por el bloqueo de Playwright con Ubuntu 26.04.
