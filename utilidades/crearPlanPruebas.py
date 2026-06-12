from openpyxl import Workbook
from openpyxl.styles import Font

wb = Workbook()
ws = wb.active
ws.title = "Plan_Pruebas_Fase3C"

headers = [
    "ID",
    "Categoría",
    "Caso de prueba",
    "Entrada",
    "Resultado esperado",
    "Estado (OK/KO)",
    "Fecha ejecución",
    "Observaciones"
]

for col_num, header in enumerate(headers, start=1):
    cell = ws.cell(row=1, column=col_num)
    cell.value = header
    cell.font = Font(bold=True)

tests = [
    ["IN-01", "Entradas", "Entrada vacía", "Enter", "Mensaje de entrada vacía", "", "", ""],
    ["IN-02", "Entradas", "Solo espacios", "   ", "Mensaje de entrada vacía", "", "", ""],
    ["IN-03", "Entradas", "Salir", "salir", "Finaliza agente", "", "", ""],
    ["IN-04", "Entradas", "Salir mayúsculas", "SALIR", "Finaliza agente", "", "", ""],
    ["IN-05", "Entradas", "Exit", "exit", "Finaliza agente", "", "", ""],
    ["IN-06", "Entradas", "Quit", "quit", "Finaliza agente", "", "", ""],
    ["TM-01", "ToolManager", "Hora", "¿Qué hora es?", "Respuesta datetime_tool", "", "", ""],
    ["TM-02", "ToolManager", "Hora alternativa", "Dime la hora actual", "Respuesta datetime_tool", "", "", ""],
    ["TM-03", "ToolManager", "Texto desconocido", "kheg", "Pide aclaración", "", "", ""],
    ["TM-04", "ToolManager", "Texto aleatorio", "asdfasdfasdf", "Pide aclaración", "", "", ""],
    ["AI-01", "OpenAI", "Saludo", "Hola", "Respuesta coherente", "", "", ""],
    ["AI-02", "OpenAI", "Resumen proyecto", "Resume qué es Marina Venture OS", "Resumen correcto", "", "", ""],
    ["AI-03", "OpenAI", "Memoria", "¿Qué recuerdas de mis proyectos?", "Uso correcto de memoria", "", "", ""],
    ["MEM-01", "Memoria", "conversation.json", "Verificación", "Existe y es válido", "", "", ""],
    ["MEM-02", "Memoria", "profile.json", "Verificación", "Existe y es válido", "", "", ""],
    ["MEM-03", "Memoria", "projects.json", "Verificación", "Existe y es válido", "", "", ""],
    ["MEM-04", "Memoria", "decisions.json", "Verificación", "Existe y es válido", "", "", ""],
    ["PER-01", "Persistencia", "Reinicio agente", "Reiniciar", "Conserva conversación reciente", "", "", ""],
    ["LOG-01", "Logging", "Archivo log", "logs/app.log", "Existe y registra eventos", "", "", ""],
]

for r, row in enumerate(tests, start=2):
    for c, value in enumerate(row, start=1):
        ws.cell(row=r, column=c, value=value)

for column in ws.columns:
    ws.column_dimensions[column[0].column_letter].width = 30

path = "/mnt/data/Marina_Venture_OS_Fase3C_Plan_Pruebas.xlsx"
wb.save(path)

print(path)
