
from agente import asignar_cama


def test_paciente_uci():
    resultado = asignar_cama(
        "Maria",
        "Neumonia",
        "Alta",
        2
    )

    assert resultado == "Asignar cama UCI"


def test_paciente_general():
    resultado = asignar_cama(
        "Pedro",
        "Fractura",
        "Baja",
        0
    )

    assert resultado == "Asignar cama hospitalaria general"


def test_lista_espera():
    resultado = asignar_cama(
        "Carlos",
        "Infarto",
        "Alta",
        0
    )

    assert resultado == "Lista de espera UCI"