# 🏥 SaludPlus Agent - Evaluación Parcial 3

## Descripción

SaludPlus Agent es un agente inteligente desarrollado en Python para apoyar la asignación de camas hospitalarias según la prioridad del paciente.

El proyecto incorpora conceptos de Inteligencia Artificial, observabilidad y monitoreo mediante métricas, registros (logs), dashboard interactivo y pruebas automatizadas.

---

## Funcionalidades

- Asignación automática de camas hospitalarias.
- Clasificación por nivel de urgencia.
- Registro de decisiones en memoria.
- Registro de eventos mediante archivos Log.
- Métricas de rendimiento del agente.
- Dashboard interactivo desarrollado con Streamlit.
- Pruebas automatizadas con Pytest.

---

## Tecnologías utilizadas

- Python 3.14
- Streamlit
- Pytest
- Logging
- GitHub

---

## Estructura del proyecto

```
EVALUACIONNR2
│
├── agente.py
├── app.py
├── dashboard/
│   └── dashboard.py
├── tests/
│   └── test_agente.py
├── logs/
│   └── agente.log
├── data/
│   └── protocolos.txt
├── README.md
└── requirements.txt
```

---

## Instalación

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

---

## Ejecutar el agente

```bash
python app.py
```

---

## Ejecutar el Dashboard

```bash
streamlit run dashboard/dashboard.py
```

Si Streamlit no está agregado al PATH:

```bash
.\.venv\Scripts\python.exe -m streamlit run dashboard/dashboard.py
```

---

## Ejecutar las pruebas

```bash
pytest
```

o

```bash
.\.venv\Scripts\python.exe -m pytest
```

---

## Métricas implementadas

El proyecto registra las siguientes métricas:

- Tiempo de respuesta (latencia)
- Cantidad de pacientes procesados
- Casos exitosos
- Frecuencia de errores
- Precisión del agente

---

## Observabilidad

El sistema genera un archivo de registro (`logs/agente.log`) que almacena:

- Paciente procesado
- Diagnóstico
- Nivel de urgencia
- Decisión tomada
- Tiempo de respuesta

---

## Dashboard

El dashboard desarrollado con Streamlit permite visualizar:

- Pacientes procesados
- Casos exitosos
- Errores
- Precisión
- Latencia promedio
- Gráfico de resultados

---

## Pruebas realizadas

Se implementaron pruebas automáticas utilizando Pytest para validar:

- Asignación de cama UCI.
- Asignación de cama hospitalaria general.
- Lista de espera cuando no existen camas disponibles.

Resultado esperado:

```
3 passed
```

---

## Autor

Jordan Caro

Ingeniería en Informática

DUOC UC