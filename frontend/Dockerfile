FROM python:3.12-slim

WORKDIR /app

# Copiar requerimientos e instalarlos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código del frontend
COPY . .

# Exponer el puerto por defecto de Streamlit (interno del contenedor)
EXPOSE 8501

# Comando para ejecutar Streamlit en producción evitando que pida el email
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]