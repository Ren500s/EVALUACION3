memoria = []

def asignar_cama(paciente, diagnostico, urgencia, camas_uci):

    if urgencia.lower() == "alta":
        if camas_uci > 0:
            decision = "Asignar cama UCI"
        else:
            decision = "Lista de espera UCI"
    else:
        decision = "Asignar cama hospitalaria general"

    registro = {
        "paciente": paciente,
        "diagnostico": diagnostico,
        "decision": decision
    }

    memoria.append(registro)

    return decision