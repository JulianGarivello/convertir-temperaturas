import streamlit as st

# Función para realizar la conversión de temperaturas
def convertir_temperatura(valor, de_escala, a_escala):
    # Si las escalas son iguales, devolvemos el mismo valor
    if de_escala == a_escala:
        return valor
    
    # Primero, convertimos el valor inicial a Celsius como medida base
    if de_escala == "Fahrenheit":
        celsius = (valor - 32) * 5.0 / 9.0
    elif de_escala == "Kelvin":
        celsius = valor - 273.15
    else: # Si ya es Celsius
        celsius = valor

    # Luego, convertimos de Celsius a la escala deseada
    if a_escala == "Fahrenheit":
        resultado = (celsius * 9.0 / 5.0) + 32
    elif a_escala == "Kelvin":
        resultado = celsius + 273.15
    else: # Si el objetivo es Celsius
        resultado = celsius
        
    return resultado

# Configuración de la página
st.set_page_config(page_title="Convertidor de Temperatura", page_icon="🌡️")

# Título y descripción de la aplicación
st.title("🌡️ Convertidor de Temperatura")
st.write("Convierte fácilmente valores entre grados Celsius (°C), Fahrenheit (°F) y Kelvin (K).")

# Crear columnas para organizar la interfaz
col1, col2 = st.columns(2)

# Opciones de escalas
escalas = ["Celsius", "Fahrenheit", "Kelvin"]

with col1:
    # Seleccionar la escala de origen
    de_escala = st.selectbox("Convertir de:", escalas)
    # Introducir el valor a convertir
    valor = st.number_input("Introduce el valor:", value=0.0, format="%.2f")

with col2:
    # Seleccionar la escala de destino
    a_escala = st.selectbox("Convertir a:", escalas, index=1)

# Lógica del botón de conversión
if st.button("Convertir", type="primary"):
    # Validar que no haya temperaturas por debajo del cero absoluto en Kelvin
    if de_escala == "Celsius" and valor < -273.15:
        st.error("Error: La temperatura no puede ser menor al cero absoluto (-273.15 °C).")
    elif de_escala == "Fahrenheit" and valor < -459.67:
        st.error("Error: La temperatura no puede ser menor al cero absoluto (-459.67 °F).")
    elif de_escala == "Kelvin" and valor < 0:
        st.error("Error: La temperatura no puede ser menor al cero absoluto (0 K).")
    else:
        # Calcular el resultado
        resultado = convertir_temperatura(valor, de_escala, a_escala)
        
        # Mostrar el resultado con un mensaje de éxito
        st.success(f"**Resultado:** {valor:.2f} {de_escala} equivalen a **{resultado:.2f} {a_escala}**")
