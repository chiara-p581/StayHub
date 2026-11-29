# Escaneo de secretos en el historial Git (G6)

Evidencia para la condición eliminatoria **G6** de los Criterios de Testing (Clase 15): sin contraseñas, tokens, claves ni certificados en ningún commit del historial.

## Control implementado

| Elemento | Detalle |
|---|---|
| Herramienta | gitleaks 8.30.1 (reglas por defecto + [.gitleaks.toml](../.gitleaks.toml)) |
| Job de CI | `secrets-scan` en [.github/workflows/security.yml](../.github/workflows/security.yml) |
| Alcance | Todos los commits de todas las ramas (`git --log-opts="--all"`, checkout con `fetch-depth: 0`) y el árbol de trabajo (`dir`) |
| Disparadores | push a `development`/`main`, PR hacia esas ramas, tags `v*-testing` y `v1.0-final`, manual y semanal |
| Si hay hallazgos | gitleaks sale con código distinto de 0 y el pipeline falla |
| Evidencia | Artefacto `secrets-evidence` (`gitleaks-report.json` y `gitleaks-tree-report.json`, 14 días). Los valores salen redactados (`--redact`) |

## Ejecución local

Para la defensa, usar un clon completo de StayHub, sin `--depth`, con el
binario [Gitleaks 8.30.1](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1)
ya instalado. Antes de la demo, actualizar las referencias y seleccionar la
versión de entrega:

```sh
git fetch origin --prune --tags
git switch --detach v1.0-final
git rev-parse --is-shallow-repository
git rev-parse --short HEAD
```

El primer `rev-parse` debe mostrar `false`. En la demo, desde la raíz del clon,
ejecutar el escaneo del historial de las referencias Git disponibles:

```sh
gitleaks git --config .gitleaks.toml --log-opts="--all" --redact --verbose .
```

El resultado esperado es `no leaks found` y código de salida 0. También se
puede comprobar el árbol de trabajo del clon limpio, como hace CI:

```sh
gitleaks dir --config .gitleaks.toml --redact --verbose .
```

## Resultado de la revisión (2026-10-28)

Historial de todas las ramas: 118 commits con diff escaneados (última revisión) (los merges sin cambios propios no tienen contenido que escanear).

| Escaneo | Resultado |
|---|---|
| gitleaks sobre historial, sin config propia | 4 hallazgos (6 coincidencias), todos falsos positivos (ver abajo) |
| gitleaks sobre historial, con `.gitleaks.toml` | 0 hallazgos |
| gitleaks sobre el árbol actual | 0 hallazgos |
| Archivos `.pem/.p12/.jks/.key/.crt/.env/mail.properties` en cualquier commit | Ninguno |
| Archivos trackeados hoy bajo `.local-security/` o `.local-demo/` | Ninguno |
| Contenido de los `StayHub.war` commiteados en el pasado (`proyecto/target/`) | Sin credenciales ni claves (`persistence.xml` sin usuario ni password) |
| Control de sanidad: secretos plantados en un repo de prueba | Detectados |

### Hallazgo 1: clave HMAC de fixture (falso positivo)

- Regla `generic-api-key`, [AutenticacionWebhookOtaTest.java:18](../proyecto/src/test/java/com/stayhub/seguridad/AutenticacionWebhookOtaTest.java#L18), commit `eecd104`.
- El valor `0123456789abcdef...` es una secuencia inventada que solo firma mensajes dentro del test. No da acceso a ningún sistema.
- **Revocación:** no aplica, no hay nada que rotar.
- **Eliminación del historial:** no se reescribió. Sería destructivo (cambia todos los hashes de commit, obliga a un force-push y rompe el trabajo del resto del equipo) para eliminar un valor que no es secreto.
- **Tratamiento:** excepción acotada a ese archivo y ese valor en `.gitleaks.toml`. Cualquier otro hallazgo sigue haciendo fallar el pipeline.

### Hallazgo 2: vector de prueba RFC 6238 (falso positivo)

- Regla `generic-api-key`, [MfaTotpTest.java:12](../proyecto/src/test/java/com/stayhub/seguridad/MfaTotpTest.java#L12), commit `c0f4b08` (rama `feature/seguridad-a`). Lo detectó el primer run del job en GitHub Actions, con 99 commits.
- `GEZDGNBVGY3TQOJQ...` es el Base32 de `12345678901234567890`, el secreto de los vectores de prueba publicados en el RFC 6238. El test lo usa para comparar contra códigos TOTP conocidos. No protege ninguna cuenta.
- **Revocación y eliminación del historial:** no aplican, por las mismas razones que el hallazgo 1.
- **Tratamiento:** segunda excepción acotada a ese archivo y ese valor en `.gitleaks.toml`.

### Hallazgo 3: contraseña débil usada como entrada inválida (falso positivo)

- Regla `generic-api-key`, [ServicioDeUsuariosCoberturaTest.java:499](../proyecto/src/test/java/com/stayhub/usuarios/service/ServicioDeUsuariosCoberturaTest.java#L499), commit `dc40a40` (tests de cobertura JaCoCo). Lo detectó el job en GitHub Actions, con 102 commits.
- `qwertyuiop12` es una contraseña débil que el test le pasa a `resetearPassword` para comprobar que el servicio la rechaza. No corresponde a ninguna cuenta.
- **Revocación y eliminación del historial:** no aplican, por las mismas razones que el hallazgo 1.
- **Tratamiento:** tercera excepción acotada a ese archivo y ese valor en `.gitleaks.toml`.

### Hallazgo 4: `curl -u "$SONAR_TOKEN:"` (falso positivo, 3 coincidencias)

- Regla `curl-auth-user`, commit `175895d` (integración con SonarCloud): [security.yml](../.github/workflows/security.yml) líneas 118 y 120 y [crear-quality-gate.sh](../sonar/crear-quality-gate.sh) línea 18. Lo detectó el job en GitHub Actions, con 118 commits.
- La regla marca cualquier `curl -u usuario:clave`. Acá la parte sensible es la **referencia a una variable de entorno** (`$SONAR_TOKEN`), no un valor literal. El token real vive en el secreto de GitHub `SONAR_TOKEN` y nunca está en el repositorio (se buscó a mano: no hay tokens `squ_`, `sqp_` ni `sqa_`, ni cadenas hexadecimales largas en `.github`, `sonar`, `docs` ni el pom).
- **Revocación:** no aplica, no se expuso ningún token.
- **Tratamiento:** cuarta excepción acotada a esos dos archivos y a la expresión `$SONAR_TOKEN` (con o sin llaves). Un token pegado como literal en esos mismos archivos seguiría siendo detectado.

Criterio para futuras excepciones: solo valores públicos o inventados que viven en tests, siempre acotados por archivo y valor, nunca por regla completa.

## Credenciales de demostración presentes en el repo (decisión consciente)

Gitleaks no las marca, pero un revisor las puede ver. Existen para que `docker compose up` funcione desde cero con un solo comando (G1) y **no deben usarse fuera del entorno local de demo**.

| Dónde | Qué | Riesgo |
|---|---|---|
| [compose.yaml](../compose.yaml), [docker/wildfly/configure.cli](../docker/wildfly/configure.cli) | Contraseña de PostgreSQL local | La base solo se expone dentro de la red de Compose |
| [docker/wildfly/configure.cli](../docker/wildfly/configure.cli) | Secretos de webhook `demo-<canal>-secret-change-me` | Solo válidos contra el entorno de demo |
| README, scripts `start-local.*`, [load-demo.sh](../docker/wildfly/load-demo.sh) | Usuario `admin@stayhub.local` con contraseña de demo (en la base hay solo el hash PBKDF2) | Cuenta ADMIN de demo |
| [postman/Stayhub usuarios.postman.collection.json](../postman/Stayhub%20usuarios.postman.collection.json) | Usuarios de ejemplo con `password123` | Datos de ejemplo para pruebas manuales |

Para producción: inyectarlos desde variables de entorno o un gestor de secretos y rotarlos. Los secretos reales (correo SMTP, TLS) ya están fuera del repo: `mail.properties`, `.env*`, `.local-security/` y `.local-demo/` están en `.gitignore`, y la contraseña del keystore TLS se genera aleatoriamente en `configurar-seguridad-local.py`.

## Verificación en CI

- El primer run del job `secrets-scan` cortó ante el hallazgo 2, lo que confirmó que el control falla cuando debe.
- Con las excepciones incluidas (commit `f928a91`), el job quedó en verde: 0 hallazgos en el historial y en el árbol. Los reportes están en el artefacto `secrets-evidence` del run.
- Link al run en verde (PR #67): https://github.com/chiara-p581/StayHub/actions/runs/40797406636/job/123197119416?pr=67
- Validación previa a la entrega (PR #108, commit de la rama `6fa2fdc`): el [job de Gitleaks](https://github.com/chiara-p581/StayHub/actions/runs/46174433794/job/141069829163?pr=108) pasó. El log del historial muestra **168 commits escaneados** y `no leaks found`. El chequeo del árbol y el paso de publicación del reporte también quedaron en verde.
- Lista de runs del workflow: https://github.com/chiara-p581/StayHub/actions/workflows/security.yml
- Al publicar `v1.0-final` desde el commit aprobado de `main`, verificar el job del tag y guardar el artefacto `secrets-evidence` para G6 antes de que venza. La evidencia del PR corresponde a una validación previa.

## Si aparece un secreto real
- Revocarlo primero en el proveedor, después eliminarlo del historial con `git filter-repo` coordinando con el equipo, y recién ahí actualizar este documento.
