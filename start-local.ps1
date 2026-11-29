param(
    [switch]$ResetData
)

$ErrorActionPreference = "Stop"
Push-Location $PSScriptRoot
try {

if (-not (Test-Path ".env")) {
    throw "Falta el archivo .env. Creálo con 'Copy-Item .env.example .env' y completá STAYHUB_DB_PASSWORD antes de volver a ejecutar."
}

$docker = Get-Command docker -ErrorAction SilentlyContinue
if ($null -eq $docker) {
    throw "No se encontró Docker. Instala Docker Desktop y vuelve a ejecutar start-local.cmd."
}

function Test-DockerDaemon {
    $errorPreferenceAnterior = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    & $docker.Source info --format '{{.ServerVersion}}' *> $null
    $codigoSalida = $LASTEXITCODE
    $ErrorActionPreference = $errorPreferenceAnterior
    return $codigoSalida -eq 0
}

Write-Host "Comprobando Docker Desktop..."
if (-not (Test-DockerDaemon)) {
    $dockerInstallRoot = Split-Path (Split-Path (Split-Path $docker.Source -Parent) -Parent) -Parent
    $desktopCandidates = @(
        (Join-Path $env:ProgramFiles 'Docker\Docker\Docker Desktop.exe'),
        (Join-Path $env:LOCALAPPDATA 'Docker\Docker Desktop.exe'),
        (Join-Path $env:LOCALAPPDATA 'Programs\DockerDesktop\Docker Desktop.exe'),
        (Join-Path $dockerInstallRoot 'Docker Desktop.exe')
    )
    $desktop = $desktopCandidates | Where-Object { $_ -and (Test-Path -LiteralPath $_) } | Select-Object -Unique -First 1
    if (-not $desktop) {
        throw "Docker está instalado, pero no se encontró Docker Desktop para iniciarlo. Ábrelo y vuelve a ejecutar start-local.cmd."
    }

    Write-Host "Iniciando Docker Desktop..."
    Start-Process -FilePath $desktop -WindowStyle Hidden
    $dockerReady = $false
    for ($attempt = 1; $attempt -le 90; $attempt++) {
        Start-Sleep -Seconds 2
        if (Test-DockerDaemon) {
            $dockerReady = $true
            break
        }
    }
    if (-not $dockerReady) {
        throw "Docker Desktop no quedó listo en 3 minutos. Revisa Docker Desktop y vuelve a ejecutar start-local.cmd."
    }
}

Write-Host "Validando la configuración de Compose..."
& $docker.Source compose config --quiet
if ($LASTEXITCODE -ne 0) { throw "La configuración de Docker Compose no es válida." }

if ($ResetData) {
    Write-Warning "Esto eliminará la base demo, usuarios, reservas, pagos y datos persistidos de JMS/XA."
    $confirmacion = Read-Host "Escribe BORRAR para continuar"
    if ($confirmacion -cne "BORRAR") {
        throw "Reinicio cancelado; no se borraron volúmenes."
    }
    & $docker.Source compose down --volumes --remove-orphans
    if ($LASTEXITCODE -ne 0) { throw "No se pudieron eliminar los volúmenes locales." }
}

Write-Host "Construyendo e iniciando StayHub, PostgreSQL y los mocks..."
& $docker.Source compose up --build --detach --wait --wait-timeout 600 postgres ota-mock pms-mock
if ($LASTEXITCODE -ne 0) { throw "No se pudo iniciar PostgreSQL y los mocks." }

Write-Host "Aplicando migraciones compatibles con bases locales existentes..."
& $docker.Source compose run --rm db-migrate
if ($LASTEXITCODE -ne 0) { throw "No se pudieron aplicar las migraciones locales." }

Write-Host "Construyendo e iniciando StayHub..."
& $docker.Source compose up --build --detach --wait --wait-timeout 600 app
if ($LASTEXITCODE -ne 0) { throw "No se pudo iniciar StayHub." }

Write-Host "Cargando datos mínimos de demostración..."
$resultadoDemo = & $docker.Source compose exec -T app /opt/jboss/load-demo.sh
if ($LASTEXITCODE -ne 0) { throw "La aplicación inició, pero no se pudieron cargar los datos demo." }
if (($resultadoDemo -join "`n") -notmatch '"hotelesDisponibles"\s*:\s*10') {
    throw "La carga terminó sin confirmar los 10 hoteles demostrativos: $($resultadoDemo -join ' ')"
}
Write-Host ($resultadoDemo -join "`n")

& "$PSScriptRoot\trust-local-certificate.cmd"
if ($LASTEXITCODE -ne 0) {
    Write-Warning "StayHub funciona, pero no se pudo configurar la confianza del certificado."
}

Write-Host ""
Write-Host "StayHub está listo: https://localhost:8443/StayHub/index.html"
Write-Host "Las credenciales de demostración están en el README (sección «Usuarios de demostración»)."
Write-Host "El certificado HTTPS es local y autofirmado; el navegador puede pedir confirmación."
Start-Process "https://localhost:8443/StayHub/index.html"
} catch {
    Write-Error $_.Exception.Message
    exit 1
} finally {
    Pop-Location
}
