import streamlit as st 
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Leer los datos de archivo
data = pd.read_csv('vehicles_us.csv')

# Para conocer la información que contiene el archivo
print(data.head())
print(data.info())

print(data['type'].unique())

st.header('Análisis de Anuncios de venta de Vehículos | Dashboard Interactivo')

# Crear histograma con botón
hist_button = st.button('Crear histograma')

# Lógica a ejecutar cuando se hace clic en el botón
if hist_button:
    # Escribir un mensaje en la aplicación
    st.write('Histograma que muestra la distribución de los diferentes tipos de vehículos anunciados en el mercado.')

    # Se crea una figura vacía y luego se añade un rastro de histograma 
    fig = go.Figure(data=[go.Histogram(x=data['type'],marker_color='lightblue')])

    # Agregar título
    fig.update_layout(title_text='Tipos de Vehículos Anunciados')
    
    st.plotly_chart(fig, use_container_width=True)

# Gráfico de dispersión con casilla de verificación
build_scatter = st.checkbox('Mostrar gráfico de dispersión')

# Lógica a ejecutar cuando se seleccione una casilla de verificación
if build_scatter:
    # Escribir un mensaje en la aplicación
    st.write('Gráfico que muestra la relación entre odómetro y precio de los vehículos anunciados.')
    
    # Crear el gráfico de dispersión
    fig = go.Figure(data=[go.Scatter(x=data['odometer'], y=data['price'], mode='markers')])
    
    # Agregar título y etiquetas
    fig.update_layout(title='Relación entre Odómetro y Precio', xaxis_title='Odómetro (millas)',yaxis_title='Precio ($)')
    
    st.plotly_chart(fig, use_container_width=True)

