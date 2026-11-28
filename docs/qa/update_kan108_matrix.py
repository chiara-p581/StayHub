from copy import copy
from pathlib import Path
from datetime import date
import openpyxl

path = Path(__file__).with_name("Matriz_Trazabilidad_StayHub.xlsx")
wb = openpyxl.load_workbook(path)
summary = wb["Resumen"]
ws = wb["Matriz"]

# Make the refresh idempotent when this helper is rerun.
for row in range(ws.max_row, 5, -1):
    case_id = str(ws.cell(row, 1).value or "")
    if case_id in {f"CP-RES-{n:03d}" for n in range(5, 11)}:
        ws.delete_rows(row, 1)

owners = {
    "KAN-2": "Magali Alfie", "KAN-4": "Agostina Bernard",
    "KAN-11": "Matil Ameijeiras", "KAN-12": "Delfina",
    "KAN-13": "Delfina", "KAN-14": "Matil Ameijeiras",
    "KAN-15": "Sabrina Apuntes", "KAN-17": "Chiara Prevosti",
    "KAN-26": "Magali Alfie", "KAN-28": "Delfina",
}
ci = "StayHub CI #151, development @ 3798e77864871dc0995883732db0ecd1da383a7d (2026-11-16)"
ci_url = "https://github.com/chiara-p581/StayHub/actions/runs/43878784436"

# Reconcile the 42 rows: preserve their original Oct 29 evidence and record the
# missing execution/build fields so the calculated execution state agrees with it.
for row in range(6, 48):
    hu = str(ws.cell(row, 2).value or "")
    ws.cell(row, 14).value = owners.get(hu, "QA: Chiara Prevosti")
    if not ws.cell(row, 17).value:
        ws.cell(row, 17).value = date(2026, 10, 29)
        ws.cell(row, 17).number_format = "dd/mm/yyyy"
    if not ws.cell(row, 16).value or str(ws.cell(row, 16).value).startswith("local-"):
        ws.cell(row, 16).value = "Ejecución histórica 29/10/2026; SHA no registrado"
    if not ws.cell(row, 23).value:
        ws.cell(row, 23).value = "Evidencia histórica (29/10/2026); no atribuir al commit actual. Responsable funcional según HU Jira; coordinación QA: Chiara Prevosti."
    ws.cell(row, 25).value = "Completa"

new = [
    ["CP-RES-005", "KAN-2", "Reservas", "Must", "CA: confirmar reserva", "Dado una reserva propia pendiente con pago aprobado,\nCuando el huésped confirma la reserva,\nEntonces queda confirmada y el hold se confirma una sola vez.", "Positivo", "Automatizada (CI)", "KAN-108", "Reserva pendiente propia y pago aprobado.", "Reserva válida; pago aprobado.", "Preparar la reserva y el pago; ejecutar confirmar.", "HTTP 200; estado CONFIRMADA; persistencia y hold consistentes.", owners["KAN-2"], "CI Docker + JUnit", "development @ 3798e77", date(2026, 11, 16), None, "ServicioDeReservasDirectaTest#confirmarReservaPendienteConfirmaHoldYGuarda", "Aprobado", f"Backend Java (819/819) y E2E en {ci_url}; evidencia #151.", None, "QA coordinadora: Chiara Prevosti.", "Completa", None],
    ["CP-RES-006", "KAN-2", "Reservas", "Must", "CA: modificar reserva", "Dado una reserva pendiente con ETag vigente y disponibilidad,\nCuando se modifica la estadía,\nEntonces se actualizan los datos, el precio y la versión sin perder el hold.", "Positivo", "Automatizada (CI)", "KAN-108", "Reserva pendiente; ETag vigente; disponibilidad suficiente.", "Nuevas fechas/tipo con cupo.", "Leer ETag; modificar con If-Match actual; consultar la reserva.", "HTTP 200; datos y precio recalculados; versión incrementada.", owners["KAN-2"], "CI Docker + JUnit", "development @ 3798e77", date(2026, 11, 16), None, "ServicioDeReservasDirectaTest#modificarReservaPendienteConHoldReemplazaElHoldYRecalculaElPrecio; ConcurrenciaETagReservaTest#etagVigenteSeAplica", "Aprobado", f"Backend Java (819/819) en {ci_url}; evidencia #151.", None, "QA coordinadora: Chiara Prevosti.", "Completa", None],
    ["CP-RES-007", "KAN-2", "Reservas", "Must", "CA: cancelar reserva", "Dado una reserva pendiente propia,\nCuando el huésped la cancela,\nEntonces queda cancelada y su hold se libera una sola vez.", "Positivo", "Automatizada (CI)", "KAN-108", "Reserva pendiente propia con hold activo.", "Reserva pendiente.", "Ejecutar cancelar; consultar estado e inventario.", "HTTP 200; estado CANCELADA; hold liberado una sola vez.", owners["KAN-2"], "CI Docker + JUnit", "development @ 3798e77", date(2026, 11, 16), None, "ServicioDeReservasDirectaTest#cancelarReservaLiberaElHoldYGuarda", "Aprobado", f"Backend Java (819/819) en {ci_url}; evidencia #151.", None, "QA coordinadora: Chiara Prevosti.", "Completa", None],
    ["CP-RES-008", "KAN-2", "Reservas", "Must", "CA: rechazar transición inválida", "Dado una reserva cancelada,\nCuando se intenta confirmarla,\nEntonces la API responde 409 y conserva el estado cancelado.", "Negativo", "Automatizada (CI)", "KAN-108", "Reserva cancelada.", "Intento de confirmación con pago presente.", "Ejecutar confirmar sobre la reserva cancelada; revisar respuesta y estado.", "HTTP 409 Conflict; no se reactiva ni modifica la reserva.", owners["KAN-2"], "CI Docker + JUnit", "development @ 3798e77", date(2026, 11, 16), None, "ServicioDeReservasDirectaTest#confirmarReservaCanceladaConPagoEsTransicionInvalida; ReservaExceptionMapperTest#unaTransicionInvalidaSeExponeComoConflict", "Aprobado", f"Backend Java (819/819) en {ci_url}; evidencia #151.", None, "State devuelve conflicto para transición no permitida. QA coordinadora: Chiara Prevosti.", "Completa", None],
    ["CP-RES-009", "KAN-2", "Reservas", "Must", "CA: concurrencia optimista", "Dado una reserva cuya versión avanzó desde que se leyó,\nCuando se modifica usando el ETag anterior en If-Match,\nEntonces la API responde 412 y no sobrescribe el cambio más reciente.", "Negativo", "Automatizada (CI)", "KAN-108", "Reserva con versión actualizada por otra operación.", "ETag obsoleto.", "Leer versión; actualizar reserva; repetir actualización con ETag previo.", "HTTP 412 Precondition Failed; permanece el dato más reciente.", owners["KAN-2"], "CI Docker + JUnit", "development @ 3798e77", date(2026, 11, 16), None, "ConcurrenciaETagReservaTest#etagObsoletoDevuelve412; #elDatoMasRecienteNoSeSobrescribe", "Aprobado", f"Backend Java (819/819) en {ci_url}; evidencia #151.", None, "QA coordinadora: Chiara Prevosti.", "Completa", None],
    ["CP-RES-010", "KAN-2", "Reservas", "Must", "CA: Idempotency-Key", "Dado un huésped autenticado y una clave Idempotency-Key válida,\nCuando repite la misma creación con la misma clave y el mismo contenido,\nEntonces recibe la misma reserva y no se duplica el hold ni la persistencia.", "Borde", "Automatizada (CI)", "KAN-108", "Huésped autenticado; clave válida no usada.", "Misma clave y mismo cuerpo en dos solicitudes.", "Crear reserva; repetir POST con la misma clave; comparar IDs y efectos.", "Se devuelve la reserva original; una sola persistencia y retención de cupo.", owners["KAN-2"], "CI Docker + JUnit", "development @ 3798e77", date(2026, 11, 16), None, "ServicioDeReservasImplTest#reintentoConMismaClaveDevuelveLaReservaSinRetenerNiPersistirOtraVez", "Aprobado", f"Backend Java (819/819) en {ci_url}; evidencia #151.", None, "La prueba directa de servicio cubre repetición; el contrato HTTP se verifica por colección REST sin un caso exclusivo de header en el reporte. QA coordinadora: Chiara Prevosti.", "Completa", None],
]

for src_row, values in zip(range(6, 12), new):
    ws.append(values)
    target = ws.max_row
    for col in range(1, 26):
        source = ws.cell(6, col)
        dest = ws.cell(target, col)
        if source.has_style:
            dest._style = copy(source._style)
        if source.number_format:
            dest.number_format = source.number_format
        if source.alignment:
            dest.alignment = copy(source.alignment)
    ws.cell(target, 17).number_format = "dd/mm/yyyy"
    ws.cell(target, 24).value = "Completa"
    ws.cell(target, 25).value = "Completa"

last = ws.max_row
summary["A2"] = "Matriz de trazabilidad de pruebas — StayHub (actualizada KAN-108)"
summary["A3"] = "Corte documental: 28/11/2026 · evidencia vigente: development @ 3798e778 · CI #151 (16/11/2026)"
summary["B6"] = 10
for row in range(6, 17):
    summary.cell(row, 3).value = None
summary["B7"] = 48
summary["B8"] = 22
summary["B9"] = 22 / 48
summary["B10"] = 48
summary["B11"] = 48
summary["B12"] = 48
summary["B13"] = 0
summary["B14"] = 0
summary["B15"] = 1
summary["B16"] = 0
summary["D6"] = "Incluye 42 casos históricos (29/10; SHA no registrado) y 6 escenarios de Reservas verificados en CI #151."
summary["D7"] = "48 total: 42 históricos + 6 escenarios nuevos de Reservas."
summary["D8"] = "22 negativos o de borde; la antigüedad de los 42 casos originales se distingue del corte actual."
summary["D9"] = "22 de 48 casos (45,8%)."
summary["D10"] = "48 con especificación completa."
summary["D11"] = "48 ejecutados según sus evidencias; 42 históricos y 6 en CI #151."
summary["D12"] = "42 históricos + 6 escenarios actuales de Reservas."
summary["D13"] = "0 fallidos en la evidencia registrada."
summary["D14"] = "0 bloqueados en la evidencia registrada."
summary["D15"] = "100% de los casos con resultado Aprobado en sus respectivos cortes."
summary["D16"] = "0 sin ejecución registrada; distinguir la fecha de evidencia por fila."
summary["A18"] = "Fuentes: KAN-108, HU vinculadas en la columna B y corrida StayHub CI #151. La fecha histórica del 29/10 no se atribuye al SHA actual."
wb.calculation.fullCalcOnLoad = True
wb.calculation.forceFullCalc = True
wb.calculation.calcMode = "auto"
wb.save(path)
