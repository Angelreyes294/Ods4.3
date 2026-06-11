
import numpy as np
import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# Título
st.write('''# ODS 4: Educación de calidad''')

st.markdown("""
Optimización de Recursos para el Fortalecimiento Educativo.
""")

st.image("educacion_canada.png", caption="Impacto de diversos factores sobre la tasa de graduación.")

# Cargar datos
datos = pd.read_csv('ODS4Canada.csv', encoding='latin-1')

# Variables del modelo
X = pd.DataFrame(datos, columns=['Inversion por alumno'])
y = datos['Porcentaje de terminacion']

# Modelo de regresión lineal
LR = LinearRegression()
LR.fit(X, y)

b1 = LR.coef_[0]
b0 = LR.intercept_

# Sidebar
st.sidebar.header("Presupuesto")

presupuesto = st.sidebar.slider(
    "Presupuesto",
    10000000000,
    45000000000,
    30000000000
)

st.sidebar.header("Distribución del presupuesto")

porcentaje_becas = st.sidebar.slider("Porcentaje de Becas", 0.0, 1.0, 0.35)
porcentaje_infra = st.sidebar.slider("Porcentaje de Infraestructura", 0.0, 1.0, 0.50)
porcentaje_docentes = st.sidebar.slider("Porcentaje de Docentes", 0.0, 1.0, 0.15)

# Datos poblacionales
numero_estudiantes = 28000000
prep_alumno = presupuesto / numero_estudiantes

# Presupuesto asignado
presupuesto_becas = presupuesto * porcentaje_becas
presupuesto_infra = presupuesto * porcentaje_infra
presupuesto_docentes = presupuesto * porcentaje_docentes

# Total
porcentaje_total = porcentaje_becas + porcentaje_infra + porcentaje_docentes
total_gastado = presupuesto * porcentaje_total

# Mostrar distribución
st.subheader("Distribución del presupuesto")

st.write(f"Becas: {porcentaje_becas:.0%}")
st.write(f"Infraestructura: {porcentaje_infra:.0%}")
st.write(f"Docentes: {porcentaje_docentes:.0%}")
st.write(f"Total asignado: {porcentaje_total:.0%}")

# Validar restricciones
if porcentaje_total != 1.0:
    st.error("El total asignado debe ser exactamente igual al 100% del presupuesto.")
elif porcentaje_becas < 0.20:
    st.warning("El presupuesto de becas no cumple con el mínimo del 20%.")
elif porcentaje_infra > 0.50:
    st.warning("El presupuesto de infraestructura excede el tope del 50%.")
elif porcentaje_docentes < 0.15:
    st.warning("La capacitación docente está por debajo del 15% obligatorio.")
else:
    st.success("Combinación de presupuesto válida.")

    st.subheader("Impacto alcanzado")

    impacto = (
        b0
        + prep_alumno * b1
        + presupuesto_infra / 100000000 * 0.15
        + presupuesto_docentes / 100000000 * 0.14
    )

    st.metric("Impacto Proyectado ODS 4", f"+{float(impacto):.3f}%")

    # Clasificación estratégica
    if porcentaje_becas >= 0.40:
        filosofia = "Bienestar Primero (Equidad y Movilidad Social)"
    elif porcentaje_infra >= 0.45:
        filosofia = "Rendimiento Estructural (Desarrollo Sostenible)"
    elif porcentaje_docentes >= 0.35:
        filosofia = "Efecto Multiplicador (Excelencia Académica)"
    else:
        filosofia = "Gobernanza Equilibrada (Modelo Balanceado)"

    st.subheader("Clasificación Estratégica del Modelo")
    st.info(f"Su propuesta óptima califica como un enfoque de: **{filosofia}**")

    # Gráfica
    distribucion = pd.DataFrame({
        "Rubro": ["Becas", "Infraestructura", "Docentes"],
        "Porcentaje": [porcentaje_becas, porcentaje_infra, porcentaje_docentes]
    })

    st.subheader("Visualización de la distribución")
    st.bar_chart(distribucion.set_index("Rubro"))
