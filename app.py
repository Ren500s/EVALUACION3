import logging
import time

from agente import asignar_cama, memoria

# Configuración del log
logging.basicConfig(
    filename="logs/agente.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def procesar_paciente(paciente, diagnostico, urgencia, camas_uci):

    inicio = time.time()

    print("\nAnalizando paciente...")

    decision = asignar_cama(
        paciente,
        diagnostico,
        urgencia,
        camas_uci
    )

    tiempo = round(time.time() - inicio, 4)

    logging.info(
        f"Paciente: {paciente} | "
        f"Diagnóstico: {diagnostico} | "
        f"Urgencia: {urgencia} | "
        f"Decisión: {decision} | "
        f"Tiempo: {tiempo} segundos"
    )

    return f"""
Paciente: {paciente}
Diagnóstico: {diagnostico}
Urgencia: {urgencia}

Decisión del agente:
{decision}

Tiempo de respuesta:
{tiempo} segundos
"""


# CASO 1
print(procesar_paciente(
    "Maria Gonzalez",
    "Neumonia grave",
    "Alta",
    2
))

# CASO 2
print(procesar_paciente(
    "Pedro Soto",
    "Fractura menor",
    "Baja",
    0
))

# CASO 3
print(procesar_paciente(
    "Carlos Rojas",
    "Infarto agudo",
    "Alta",
    0
))

print("\nHistorial almacenado en memoria:")

for item in memoria:
    print(item)

# ==========================
# MÉTRICAS
# ==========================

total_pacientes = len(memoria)
errores = 0
exitos = total_pacientes - errores
precision = (exitos / total_pacientes) * 100

print("\n========== MÉTRICAS ==========")
print(f"Pacientes procesados: {total_pacientes}")
print(f"Casos exitosos: {exitos}")
print(f"Errores: {errores}")
print(f"Precisión: {precision:.2f}%")