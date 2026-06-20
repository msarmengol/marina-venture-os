# Usamos una imagen oficial y ligera de Python estable
FROM python:3.12-slim

# Establecemos el directorio de trabajo dentro del contenedor
WORKDIR /app

# Evita que Python escriba archivos .pyc en el disco
ENV PYTHONDONTWRITEBYTECODE=1
# Evita que Python almacene en búfer la salida de consola (útil para ver los logs en tiempo real)
ENV PYTHONUNBUFFERED=1

# Copiamos primero el archivo de requerimientos para aprovechar la caché de Docker
COPY requirements.txt /app/

# Instalamos las dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el resto del código de la aplicación al contenedor
COPY . /app/

# Exponemos el puerto en el que correrá Uvicorn internamente
EXPOSE 8000

# Comando para ejecutar la aplicación en producción (sin --reload)
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]