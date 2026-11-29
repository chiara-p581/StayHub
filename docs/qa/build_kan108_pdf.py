from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, Image

OUT = Path(__file__).with_name("Clase15_Grupo2_StayHub_Testing.pdf")
BLUE = colors.HexColor("#17365D")
GOLD = colors.HexColor("#D6A84F")
PALE = colors.HexColor("#EEF3F8")
GREEN = colors.HexColor("#E4F3E7")
RED = colors.HexColor("#FCE8E6")
GRAY = colors.HexColor("#536171")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleStay", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=BLUE, alignment=TA_CENTER, spaceAfter=8))
styles.add(ParagraphStyle(name="SubStay", parent=styles["Normal"], fontSize=9, leading=13, textColor=GRAY, alignment=TA_CENTER, spaceAfter=12))
styles.add(ParagraphStyle(name="HStay", parent=styles["Heading2"], fontSize=13, leading=16, textColor=BLUE, spaceBefore=8, spaceAfter=6))
styles.add(ParagraphStyle(name="BodyStay", parent=styles["BodyText"], fontSize=9, leading=12, spaceAfter=5))
styles.add(ParagraphStyle(name="SmallStay", parent=styles["BodyText"], fontSize=7.2, leading=9, textColor=GRAY))
styles.add(ParagraphStyle(name="Cell", parent=styles["BodyText"], fontSize=7.3, leading=9))
styles.add(ParagraphStyle(name="CellHead", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=7.5, leading=9, textColor=colors.white))

def P(value, style="Cell"):
    return Paragraph(str(value).replace("&", "&amp;"), styles[style])

def grid(data, widths, repeatRows=1):
    t = Table(data, colWidths=widths, repeatRows=repeatRows, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLUE),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), .35, colors.HexColor("#BCC8D5")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PALE]),
    ]))
    return t

def footer(canvas, doc):
    canvas.saveState()
    w, h = landscape(A4)
    canvas.setStrokeColor(GOLD)
    canvas.setLineWidth(1.2)
    canvas.line(15*mm, 12*mm, w-15*mm, 12*mm)
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(GRAY)
    canvas.drawString(15*mm, 7*mm, "StayHub · KAN-108 · Corte documental 28/11/2026")
    canvas.drawRightString(w-15*mm, 7*mm, f"Página {doc.page}")
    canvas.restoreState()

doc = SimpleDocTemplate(str(OUT), pagesize=landscape(A4), rightMargin=15*mm, leftMargin=15*mm, topMargin=13*mm, bottomMargin=18*mm, title="StayHub - Informe de pruebas KAN-108")
story = [
    P("StayHub · Informe de ejecución y seguridad", "TitleStay"),
    P("KAN-108 · Corte documental 28/11/2026 · development @ fda3d296 · CI #159 del 28/11/2026 (10/10 jobs aprobados)", "SubStay"),
    P("Alcance y criterio de fecha", "HStay"),
    P("40 casos conservan evidencia histórica del 29/10/2026, sin SHA registrado. Se verificaron ocho casos en #159: los seis casos de Reservas requeridos y dos referencias corregidas de Carrito. Las cifras detalladas de suites, performance y ZAP provenientes de #151 se identifican como históricas; no se atribuyen al nuevo run.", "BodyStay"),
    grid([[P("Suite", "CellHead"), P("Último CI #159", "CellHead"), P("Métrica detallada con fuente", "CellHead")],
          [P("Backend Java JUnit"), P("Job aprobado"), P("#151: 819 aprobadas; 0 fallidas; 0 errores; 0 omitidas")],
          [P("Integración PostgreSQL + Artemis"), P("Job backend aprobado"), P("#151: 19 aprobadas; 0 fallidas; 0 errores")],
          [P("Frontend Node"), P("Job aprobado"), P("#151: 26 aprobadas; 0 fallidas")],
          [P("Playwright responsive/accesibilidad"), P("Job aprobado; Chromium instaló"), P("#151: 209 aprobadas; #159 confirma corrección del runner")],
          [P("Newman REST/Canales/SOAP + E2E"), P("Jobs Docker/E2E aprobados"), P("Sin fallos reportados en #159")],
          [P("k6"), P("Job aprobado"), P("#151: 50 VU/5 min; p95 8,64 ms; errores HTTP 0,000%")],
          [P("SonarCloud"), P("Gate PASSED en development @ fda3d296"), P("Dashboard actual: cobertura new code 62,77%; duplicación 0,51%")],
          [P("OWASP ZAP autenticado"), P("Job aprobado"), P("#151: 135 PASS; 0 FAIL; 8 WARN")]],
         [49*mm, 64*mm, 139*mm]),
    Spacer(1, 4*mm),
    P("El fallo de #155 en Playwright/Chromium para ubuntu26.04-x64 quedó corregido. CI #159 aprobó los 10 jobs, incluido Responsive y accesibilidad, sobre el mismo árbol que quedó integrado en development como fda3d296. Las métricas detalladas de #151 se conservan con su fuente y no se presentan como cifras nuevas.", "SmallStay"),
    P("CI actual: https://github.com/chiara-p581/StayHub/actions/runs/46190513825 · SonarCloud actual: https://sonarcloud.io/summary/new_code?id=stayhub_stayhub&branch=development", "SmallStay"),
    PageBreak(),
    P("Reservas · escenarios trazables de KAN-108", "TitleStay"),
    P("HU KAN-2 · pruebas unitarias de servicio/API incluidas en Backend Java #159. Los escenarios de ETag e idempotencia se identifican por el test concreto; la repetición de clave se prueba a nivel de servicio.", "SubStay"),
]
res_cases = [
    ("CP-RES-005 · Confirmar", "Dado una reserva propia pendiente con pago aprobado, cuando el huésped confirma, entonces queda confirmada y el hold se confirma una vez.", "HTTP 200; estado CONFIRMADA.", "ServicioDeReservasDirectaTest#confirmarReservaPendienteConfirmaHoldYGuarda"),
    ("CP-RES-006 · Modificar", "Dado una reserva pendiente, disponibilidad y ETag vigente, cuando modifica la estadía con If-Match, entonces se actualizan datos, precio y versión.", "HTTP 200; hold reemplazado sin pérdida.", "ServicioDeReservasDirectaTest#modificarReservaPendienteConHoldReemplazaElHoldYRecalculaElPrecio; ConcurrenciaETagReservaTest#etagVigenteSeAplica"),
    ("CP-RES-007 · Cancelar", "Dado una reserva pendiente propia, cuando el huésped la cancela, entonces queda cancelada y el hold se libera una sola vez.", "HTTP 200; estado CANCELADA.", "ServicioDeReservasDirectaTest#cancelarReservaLiberaElHoldYGuarda"),
    ("CP-RES-008 · Transición inválida", "Dado una reserva cancelada, cuando se intenta confirmarla, entonces la API responde 409 y mantiene el estado.", "HTTP 409 Conflict; no se reactiva.", "ServicioDeReservasDirectaTest#confirmarReservaCanceladaConPagoEsTransicionInvalida; ReservaExceptionMapperTest#unaTransicionInvalidaSeExponeComoConflict"),
    ("CP-RES-009 · If-Match vencido", "Dado una reserva que se modificó desde su lectura, cuando se envía el ETag anterior, entonces responde 412 y conserva el cambio reciente.", "HTTP 412 Precondition Failed.", "ConcurrenciaETagReservaTest#etagObsoletoDevuelve412; ConcurrenciaETagReservaTest#elDatoMasRecienteNoSeSobrescribe"),
    ("CP-RES-010 · Idempotency-Key", "Dado un huésped y una clave válida, cuando repite la creación con el mismo cuerpo y clave, entonces recibe la reserva original sin duplicar persistencia ni hold.", "Un solo efecto de negocio; mismo identificador.", "ServicioDeReservasImplTest#reintentoConMismaClaveDevuelveLaReservaSinRetenerNiPersistirOtraVez"),
]
story.append(grid([[P("Caso", "CellHead"), P("Dado / Cuando / Entonces", "CellHead"), P("Esperado", "CellHead"), P("Test / evidencia", "CellHead")]] + [[P(c), P(b), P(e), P(t)] for c,b,e,t in res_cases], [42*mm, 94*mm, 48*mm, 68*mm]))
story += [Spacer(1, 4*mm), P("Evidencia: Backend Java, Integración Docker y E2E aprobaron en #159; CI #151 registró 819/819 JUnit aprobadas. La colección REST ejecutó el flujo de reservas; el caso de repetición con la misma clave está identificado por su prueba de servicio. La matriz XLSX conserva precondiciones, datos, pasos, responsables y resultados.", "SmallStay"), PageBreak(), P("Seguridad · matriz SEC01–SEC13 en formato BDD", "TitleStay"), P("QA responsable/coordinadora: Chiara Prevosti. La asignación operativa de casos está distribuida por responsable funcional de cada HU en Jira; ver matriz XLSX.", "SubStay")]

sec_rows = [
    ("SEC01", "Cliente sin certificado PMS confiable", "Invoca SOAP de integración", "Se rechaza; no se ejecuta la operación"),
    ("SEC02", "Usuario altera email/precio", "Crea reserva o paga", "Identidad e importe los decide el servidor"),
    ("SEC03", "Huésped conoce ID ajeno/admin", "Consulta o modifica recurso", "403/404 sin fuga de datos"),
    ("SEC04", "Dato contiene HTML/script/URL peligrosa", "La interfaz lo renderiza", "Se trata como texto seguro; no se ejecuta"),
    ("SEC05", "Cuenta/IP excede límites o cuerpo supera máximo", "Repite/enviar solicitud", "429/413; límites y timeouts respetados"),
    ("SEC06", "Mutación sin CSRF o transporte inseguro", "Intenta cambiar estado", "Solicitud rechazada; cabeceras y cookies seguras"),
    ("SEC07", "Webhook sin firma/fuera de tiempo/nonce repetido", "Solicita sincronización", "Rechazado; no se encola"),
    ("SEC08", "URL HTTP, loopback o red privada", "Configura proveedor o inicia egress", "Se rechaza antes de conectar"),
    ("SEC09", "Abuso de login o admin sin MFA", "Continúa autenticación/usa función protegida", "Rate limit; admin requiere MFA"),
    ("SEC10", "Retorno externo/absoluto/ambiguo", "Login termina", "Usa destino local de allowlist"),
    ("SEC11", "Commit contiene dependencia o secreto potencial", "Se ejecuta CI de seguridad", "Se publican SCA/SBOM/secret scan; 0 vulnerabilidades OSV/npm en #151"),
    ("SEC12", "Clave duplicada, ETag obsoleto o error transaccional", "Reintenta/modifica/persiste", "No duplica efecto; 412 o rollback consistente"),
    ("SEC13", "Solicitud inválida causa error", "API la rechaza", "Problem Details + correlation ID sin datos internos"),
]
story.append(grid([[P("Control", "CellHead"), P("Dado", "CellHead"), P("Cuando", "CellHead"), P("Entonces", "CellHead")]] + [[P(a),P(b),P(c),P(d)] for a,b,c,d in sec_rows], [21*mm, 79*mm, 68*mm, 84*mm]))
story += [PageBreak(), P("Defectos y referencias", "TitleStay"), P("Estados Jira consultados al 28/11/2026:", "HStay"), grid([[P("Jira", "CellHead"), P("Estado", "CellHead"), P("Evidencia relacionada", "CellHead")],
     [P("KAN-83"), P("Finalizada"), P("CI #159 verde; #151 conserva el conteo de integración")],
     [P("KAN-91"), P("Finalizada"), P("Integración Docker/E2E aprobados en #159")],
     [P("KAN-92"), P("Finalizada"), P("Backend e integración aprobados en #159")],
     [P("KAN-99"), P("Finalizada"), P("Job ZAP autenticado aprobado en #159")]], [30*mm, 30*mm, 192*mm]),
     P("Quality Gate actual", "HStay"), P("CI #159 registra QUALITY GATE PASSED sobre development @ fda3d296; la pantalla de SonarCloud consultada el 28/11/2026 también muestra Passed y ese SHA. La vista New Code indica cobertura 62,77%, duplicación 0,51%, 18 issues, 0 accepted issues y 211 líneas nuevas. La captura siguiente corresponde al análisis actual; el artefacto backend-evidence de #159 conserva el detalle de CI: https://github.com/chiara-p581/StayHub/actions/runs/46190513825/artifacts/15281164957.", "BodyStay"),
     Image(str(Path(__file__).with_name("sonarcloud-quality-gate-development-fda3d296.png")), width=128*mm, height=90.6*mm),
     P("Fuentes: Matriz_Trazabilidad_StayHub.xlsx · MATRIZ_SEC.md · INFORME_EJECUCION_PRUEBAS.md · REGISTRO_DEFECTOS.md · dashboard SonarCloud de development.", "SmallStay")]

doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT)
