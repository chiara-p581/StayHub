#!/usr/bin/env sh
set -eu

if [ ! -f .env ]; then
  echo "Falta el archivo .env." >&2
  echo "Creálo con:  cp .env.example .env" >&2
  echo "y completá STAYHUB_DB_PASSWORD antes de volver a ejecutar." >&2
  exit 1
fi

echo "Construyendo e iniciando StayHub, PostgreSQL y los mocks..."
docker compose config --quiet
docker compose up --build --detach --wait --wait-timeout 600 postgres ota-mock pms-mock
docker compose run --rm db-migrate
docker compose up --build --detach --wait --wait-timeout 600 app

echo "Cargando datos mínimos de demostración..."
docker compose exec -T app /opt/jboss/load-demo.sh

printf '\nStayHub está listo: https://localhost:8443/StayHub/index.html\n'
echo "Las credenciales de demostración están en el README (sección «Usuarios de demostración»)."
echo "El certificado HTTPS es local y autofirmado; el navegador puede pedir confirmación."
