# Informe de seguridad y matriz SEC — KAN-72

Fecha de corte documental: **28 de noviembre de 2026**

Última versión con corrida completa verde: `development` @ `fda3d2960a21948e0850c39948380c6eac1c59b0` (CI #159, 28/11/2026). El run usó `001d4e4b5a0821883bd4670219836af9ce95daa8` antes de integrar el PR #110; ambos commits tienen el mismo árbol de código.

Ejecución: [StayHub CI #159](https://github.com/chiara-p581/StayHub/actions/runs/46190513825)

La corrida programada [#155](https://github.com/chiara-p581/StayHub/actions/runs/45212701006) falló solamente en Responsive y accesibilidad por incompatibilidad de Playwright 1.56.1 con Chromium en Ubuntu 26.04. El runner se corrigió y CI #159 aprobó ese job con Chromium, axe/WCAG 2.2 AA y Lighthouse. El job ZAP autenticado también aprobó en #159.

## Criterio de evaluación

- **CUMPLE:** existe control implementado y evidencia automatizada o reproducible.
- **NO CUMPLE:** el control requerido no está implementado o una prueba demuestra el fallo.
- **NO VERIFICABLE:** no hay evidencia suficiente para afirmar el resultado.

La matriz distingue el estado comprobado de los riesgos residuales. No se considera evidencia una afirmación generada por IA: cada conclusión remite a código, pruebas, Jira o artefactos de CI.

## Matriz SEC01–SEC13

| Criterio | Amenaza y control validado | Evidencia | Estado | Riesgo residual / decisión |
| --- | --- | --- | --- | --- |
| SEC01 | SOAP del PMS autenticado con certificado cliente y separado de la sesión REST. | [KAN-31](https://agostinabernard.atlassian.net/browse/KAN-31), job `Integración Docker`, `PmsLegacyServiceImplTest`. | **CUMPLE** | La clave y el truststore son secretos de ambiente; nunca se versionan. |
| SEC02 | Identidad tomada de la sesión y precio calculado en servidor para reservas/pagos. | [KAN-32](https://agostinabernard.atlassian.net/browse/KAN-32), JUnit de Reservas/Pagos y recorridos E2E. | **CUMPLE** | Los datos históricos de prueba deben conservar propietario válido o eliminarse de forma consistente. |
| SEC03 | Autorización por objeto en reservas, pagos y funciones administrativas. | [KAN-33](https://agostinabernard.atlassian.net/browse/KAN-33), `live-security-matrix.spec.cjs`, 6 escenarios verdes. | **CUMPLE** | Todo recurso nuevo debe incorporarse a la matriz BOLA. |
| SEC04 | Salidas DOM sanitizadas; DOMPurify se sirve localmente y se bloquean eventos, scripts y URLs `javascript:`. | [KAN-34](https://agostinabernard.atlassian.net/browse/KAN-34), `proyecto/ui-security/seguridad.test.cjs`, job Frontend. | **CUMPLE** | CSP mantiene `unsafe-inline` sólo para estilos; no se habilita en scripts. |
| SEC05 | Tamaño/cantidad de solicitudes, rate limiting, timeouts y límites de recursos; carga nominal validada. | [KAN-35](https://agostinabernard.atlassian.net/browse/KAN-35), `SeguridadHttpFilterTest`, [KAN-98](../tickets/KAN-98-PRUEBA-CARGA.md). | **CUMPLE** | La invalidación distribuida del rate limit no fue probada en múltiples nodos; el despliegue evaluado usa un nodo. |
| SEC06 | HTTPS, HSTS, CSP, cabeceras, cookies `Secure`/`HttpOnly`/`SameSite` y defensa CSRF. | [KAN-36](https://agostinabernard.atlassian.net/browse/KAN-36), `SeguridadHttpFilterTest`, `SeguridadDeclarativaTest`, ZAP. | **CUMPLE** | Respuestas propias de la raíz de WildFly quedan fuera del contexto `/StayHub`; no exponen negocio. |
| SEC07 | Webhooks OTA autenticados por canal con HMAC, timestamp y nonce anti-replay. | [KAN-37](https://agostinabernard.atlassian.net/browse/KAN-37), `AutenticacionWebhookOtaTest`, Newman/E2E. | **CUMPLE** | Los secretos por canal deben cargarse desde configuración del ambiente y rotarse. |
| SEC08 | Egress restringido: HTTPS, allowlist de hosts y bloqueo de loopback/redes privadas para evitar SSRF. | [KAN-38](https://agostinabernard.atlassian.net/browse/KAN-38), `ConfiguracionCanalesTest`, `ConfiguracionCanales`. | **CUMPLE** | Incorporar cada proveedor nuevo a la allowlist y repetir la prueba DNS/URL. |
| SEC09 | Login con límites y bloqueo temporal, recuperación segura, sesión renovada y MFA obligatorio para administradores. | [KAN-39](https://agostinabernard.atlassian.net/browse/KAN-39), `ProteccionLoginTest`, pruebas MFA y E2E de sesión. | **CUMPLE** | La clave maestra MFA es configuración obligatoria de cada ambiente, no un dato compartido por Git. |
| SEC10 | Retorno posterior al login limitado a una allowlist de páginas locales; rechazo de esquemas, barras y codificaciones ambiguas. | [KAN-40](https://agostinabernard.atlassian.net/browse/KAN-40) finalizado y revisión reproducible de `destinoLocalSeguro` en `login-1.js`. | **CUMPLE** | Toda pantalla nueva que necesite retorno debe añadirse explícitamente a la allowlist. |
| SEC11 | Cadena de suministro: versiones fijadas, auditoría OSV/npm, SBOM, escaneo de secretos y librerías frontend locales. | `security-evidence`, `secrets-evidence`, [ESCANEO_SECRETOS.md](../ESCANEO_SECRETOS.md). | **CUMPLE** | Dependabot puede proponer actualizaciones, pero cada PR debe atravesar el pipeline completo. |
| SEC12 | Persistencia y reglas: ownership, transacciones, claves idempotentes, concurrencia optimista y restricciones de datos. | `PersistenciaSeguridadTest`, [KAN-94](https://agostinabernard.atlassian.net/browse/KAN-94), [KAN-95](https://agostinabernard.atlassian.net/browse/KAN-95), [KAN-96](https://agostinabernard.atlassian.net/browse/KAN-96). | **CUMPLE** | La expiración automática de holds fue declarada fuera del alcance funcional actual; KAN-83 ampliará pruebas con infraestructura real. |
| SEC13 | Errores centralizados con Problem Details, correlation ID, auditoría persistente y logs sanitizados. | [KAN-97](https://agostinabernard.atlassian.net/browse/KAN-97), `RespuestaSeguraFilterTest`, `ErrorInesperadoMapperTest`, `AuditoriaSeguridad`. | **CUMPLE** | La retención/rotación del log depende de la configuración operativa de WildFly. |

## Herramientas y resultados independientes

| Control | Resultado comprobado | Evidencia |
| --- | --- | --- |
| OWASP ZAP autenticado | Job aprobado en #159; el conteo detallado previo fue 0 FAIL, 135 PASS y 8 WARN en #151 | [artefacto #159](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15280614985) |
| SonarCloud | Quality Gate PASSED en development @ fda3d296 | [dashboard actual](https://sonarcloud.io/summary/new_code?id=stayhub_stayhub&branch=development), [job y artefacto #159](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281164957) |
| OSV y npm audit | Jobs aprobados en #159 | [security-evidence #159](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281223640) |
| Gitleaks | Job completado correctamente en #159 | [secrets-evidence #159](https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15280773711) |
| SAST/Pruebas | Jobs de Backend, Frontend y accesibilidad aprobados en #159; conteos detallados previos se citan como #151 | [Informe de ejecución](INFORME_EJECUCION_PRUEBAS.md) |

## Estado actual de los riesgos técnicos en Jira

| Jira | Riesgo | Tratamiento actual |
| --- | --- | --- |
| [KAN-83](https://agostinabernard.atlassian.net/browse/KAN-83) | Pruebas de integración con PostgreSQL y Artemis reales. | **Finalizada** en Jira al 28/11/2026; Backend Java aprobó en #159; #151 conserva el conteo de 19 pruebas. |
| [KAN-91](https://agostinabernard.atlassian.net/browse/KAN-91) | Recuperación ante caída del broker JMS. | **Finalizada** en Jira al 28/11/2026; integración Docker/E2E aprobada en #159; los detalles de reinicio/reentrega están en #151. |
| [KAN-92](https://agostinabernard.atlassian.net/browse/KAN-92) | Idempotencia de consumidores JMS. | **Finalizada** en Jira al 28/11/2026; Backend e integración aprobaron en #159. |

Las tres brechas ya no se informan como abiertas: Jira las marca Finalizada. Se conserva su trazabilidad en [REGISTRO_DEFECTOS.md](REGISTRO_DEFECTOS.md).

## Criterios SEC expresados como Dado / Cuando / Entonces

| Criterio | Dado | Cuando | Entonces |
| --- | --- | --- | --- |
| SEC01 | Un cliente sin certificado PMS confiable. | Invoca el endpoint SOAP de integración. | Se rechaza el acceso y no se ejecuta la operación. |
| SEC02 | Un usuario autenticado que altera email o precio en el request. | Crea una reserva o paga. | La identidad y el importe se obtienen del servidor; los datos manipulados no autorizan la operación. |
| SEC03 | Un huésped que conoce el identificador de un recurso ajeno o administrativo. | Consulta o modifica ese recurso. | Se responde 403/404 según el contrato y no se filtran datos de otro propietario. |
| SEC04 | Una respuesta contiene HTML/script/URL peligrosa controlada por usuario. | La interfaz renderiza el dato. | El contenido activo se muestra como texto seguro o se elimina y no se ejecuta. |
| SEC05 | Una cuenta/IP excede límites o el cuerpo supera el máximo. | Repite solicitudes o envía el cuerpo. | Se aplican límites/timeouts y se devuelve 429/413; la carga nominal de 50 VU queda bajo umbral. |
| SEC06 | Una solicitud mutadora carece de CSRF o usa transporte inseguro. | Intenta cambiar estado o acceder por HTTP. | Se rechaza y se mantienen los flags de cookies y cabeceras configuradas. |
| SEC07 | Un webhook OTA tiene firma inválida, timestamp vencido o nonce repetido. | Solicita sincronización. | Falla la autenticación y no se encola una operación aceptada. |
| SEC08 | Una URL de proveedor usa HTTP, loopback o destino privado. | Se configura o intenta una llamada externa. | Se rechaza antes de iniciar la conexión. |
| SEC09 | Una cuenta acumula fallos o un administrador no validó MFA. | Intenta iniciar sesión, continuar o usar función protegida. | Se limita el acceso; la función admin exige MFA y la recuperación no expone credenciales. |
| SEC10 | El parámetro de retorno es externo, absoluto o ambiguo. | Finaliza el login. | Se ignora el destino no permitido y se usa una página local de la allowlist. |
| SEC11 | Un commit introduce dependencias o posibles secretos. | Corre el pipeline de seguridad. | OSV/npm y el escaneo de secretos publican evidencia; los jobs aprobaron en #159. |
| SEC12 | Hay clave idempotente repetida, ETag obsoleto o fallo durante transacción. | Se reintenta, modifica o persiste. | No se duplica el efecto, ETag obsoleto devuelve 412 y el límite transaccional preserva consistencia. |
| SEC13 | Una solicitud inválida ocasiona error de aplicación. | El servidor la rechaza. | Devuelve Problem Details con correlation ID, sin traza ni secreto interno. |

## Conclusión

Los trece criterios SEC poseen control implementado y evidencia trazable en `fda3d296`. ZAP aprobó en #159; los conteos detallados disponibles de #151 fueron 0 FAIL, 8 advertencias y 135 PASS. El Quality Gate actual aprobó. KAN-83, KAN-91 y KAN-92 figuran como Finalizada en Jira al corte de este informe.
