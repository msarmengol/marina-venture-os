import os
import streamlit as st
import requests
from dotenv import load_dotenv

# Cargar variables de entorno (útil para desarrollo local)
load_dotenv()

# Configurar la URL del Backend (API)
# En local usará http://localhost:8000 por defecto, en producción se inyectará la URL externa o la del contenedor.
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(
    page_title="Marina Venture OS - Chat",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Marina Venture OS")
st.caption("Interfaz de chat para interactuar con tu agente de IA personal")

# Inicializar el historial de chat en la sesión de Streamlit si no existe
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mostrar los mensajes anteriores del historial
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Capturar la entrada del usuario
if user_input := st.chat_input("¿En qué puedo ayudarte hoy?"):
    # Añadir el mensaje del usuario al historial y mostrarlo en pantalla
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Mostrar indicador de carga mientras el agente responde
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("*Pensando...*")
        
        try:
            # Petición POST a la API de FastAPI
            # Ajusta el endpoint ("/query", "/chat") y el JSON según tu api.py
            response = requests.post(
                f"{BACKEND_URL}/chat", 
                json={"message": user_input},
                timeout=60  # Tiempo de espera en segundos para respuestas del LLM
            )
            
            if response.status_code == 200:
                data = response.json()
                # Ajusta la clave de respuesta si la tuya se llama diferente (ej: data.get("response"))
                assistant_response = data.get("response", "No se recibió respuesta en el formato esperado.")
            else:
                assistant_response = f"Error de la API (Código {response.status_code}): {response.text}"
                
        except requests.exceptions.RequestException as e:
            assistant_response = f"No se pudo conectar con el agente. ¿Está la API encendida? Detalles: {e}"

        # Actualizar el marcador de posición con la respuesta real y guardarla en la sesión
        message_placeholder.markdown(assistant_response)
        st.session_state.messages.append({"role": "assistant", "content": assistant_response})