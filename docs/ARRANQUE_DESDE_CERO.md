# Arranque desde cero (G1)

Evidencia para la condición de admisibilidad G1 de los Criterios de Testing: clonando el
repositorio en una máquina limpia, el sistema completo (app, base, broker, mocks SOAP/REST)
levanta con un único comando documentado en ≤ 15 minutos.

## Resultado

| Medición | Valor |
|---|---|
| **Tiempo total** | **718 s = 11 min 58 s** |
| Umbral G1 | 900 s = 15 min |
| Margen | 182 s (20,2%) |
| Código de salida | 0 |
| Fecha y hora | 29/11/2026, 12:40:27 a 12:52:25 (UTC−3) |
| Commit medido | `b6e437fd78e2891c4bed1a833eb346accc73cddd` (`main`) |

## Entorno de la medición

| Elemento | Detalle |
|---|---|
| Sistema operativo | Ubuntu 24.04.4 LTS |
| CPU / RAM | 14 núcleos / 54 GiB |
| Disco | 1,8 TB, 15% utilizado |
| Docker | 29.3.0 (build 5927d80), storage driver `overlay2` |
| Docker Compose | v2.29.2-desktop.2 |

## Precondiciones verificadas antes de medir

Se comprobaron una por una para que la medición corresponda a un arranque en frío real:

- Clon nuevo del repositorio en un directorio vacío (0,19 s).
- Sin contenedores del proyecto `stayhub-local`.
- Sin volúmenes del proyecto `stayhub-local`.
- Las cuatro imágenes base ausentes del disco: `postgres:18.6-alpine3.24`,
  `maven:3.9-eclipse-temurin-17`, `quay.io/wildfly/wildfly:41.0.0.Final-jdk21`
  y `eclipse-temurin:17-jre`.
- Puertos 8443, 9091 y 9080 libres.

## Comando ejecutado

```sh
sh start-local.sh
```

Un único comando, sin pasos previos de configuración. El archivo `start-local.sh` tiene
modo 644 en el repositorio, por lo que se invoca mediante `sh` y no como `./start-local.sh`.

## Cronología

Tiempos relativos al inicio del comando.

| Hito | Tiempo |
|---|---|
| Imagen `postgres` descargada | 0:58 |
| Mock SOAP del PMS compilado y empaquetado | 5:17 |
| Contenedores `postgres`, `ota-mock` y `pms-mock` healthy | 5:25 |
| Migración `001-sincronizacion-procesada.sql` aplicada | 5:26 |
| Compilación de StayHub iniciada | 5:40 |
| `StayHub.war` empaquetado | 11:37 |
| Imagen de la aplicación construida, contenedor `app` creado | 11:42 |
| Contenedor `app` iniciado | 11:43 |
| **Contenedor `app` healthy** | **11:53** |
| Datos de demostración cargados, sistema listo | **11:58** |

## Verificación funcional posterior al arranque

| Comprobación | Resultado |
|---|---|
| `GET https://localhost:8443/StayHub/api/hoteles` | 10 hoteles; el primero es «StayHub Palermo» |
| `GET http://localhost:9091/PmsLegacyService?wsdl` (mock SOAP del PMS) | HTTP 200 |
| `GET http://localhost:9080/health` (mock REST de OTAs) | HTTP 200 |
| `GET https://localhost:8443/StayHub/soap/integracion-pms?wsdl` sin certificado cliente | HTTP 401, conforme a SEC01 |
| Estado de los contenedores `app`, `postgres`, `ota-mock`, `pms-mock` | Los cuatro healthy |
