Documentación de Despliegue y Arquitectura

Proyecto: Marina Venture OS
Estado: Fase de Despliegue Inicial Completada
Fecha de actualización: Junio de 2026

1. Estado Actual de la Arquitectura

Se ha implementado una arquitectura de despliegue contenerizada basada en
microservicios simplificados, garantizando el aislamiento de la aplicación, su
portabilidad y una gestión automatizada de la seguridad de la capa de transporte
(SSL/TLS).

El flujo de despliegue implementado se compone de los siguientes hitos técnicos:

  - Servidor Dedicado (VPS): Configurado sobre la infraestructura de OVH Cloud,
    ejecutando un sistema operativo Linux (Ubuntu) y protegido mediante un
    cortafuegos nativo a nivel de sistema operativo (ufw).
  - Contenerización: La API de Python (Uvicorn / FastAPI) se ejecuta de forma
    aislada dentro de un contenedor Docker, garantizando la consistencia del
    entorno independientemente del hardware subyacente.
  - Orquestación: Configurada mediante Docker Compose, lo que permite coordinar
    el ciclo de vida de la aplicación y sus servicios auxiliares con un único
    archivo de configuración.
  - Gestión de Redes y DNS: El dominio msarmengol.cloud ha sido configurado en
    su zona DNS delegando el subdominio específico api.msarmengol.cloud mediante
    un Registro Tipo A hacia la IP pública del VPS.
  - Proxy Inverso y SSL Automatizado: Se ha incorporado Caddy como puerta de
    entrada segura. Caddy intercepta el tráfico entrante de internet, gestiona y
    renueva automáticamente los certificados SSL de Let's Encrypt, y redirige el
    tráfico HTTPS al puerto interno de la API.

2. Detalle Técnico de los Componentes

La infraestructura del servidor se estructura de la siguiente manera:

[Cliente] ---> https://api.msarmengol.cloud (Puerto 443) 
                     |
                     v
             [Cortafuegos UFW]
                     |
                     v
             [Contenedor Caddy] (Proxy Inverso & SSL)
                     |  (Red Interna Docker)
                     v
             [Contenedor API] (Uvicorn - Puerto 8000)

A. VPS e Infraestructura Base

  - Proveedor: OVH Cloud.
  - IP Pública: 51.210.46.249.
  - Sistema Operativo: Ubuntu 26.04 LTS (o equivalente actual de distribución
    Linux estable).
  - Cortafuegos (UFW):
      - Puerto 22/tcp (SSH): Permitido para administración.
      - Puerto 80/tcp (HTTP): Permitido para redirecciones de Caddy.
      - Puerto 443/tcp (HTTPS): Permitido para tráfico de datos seguro.

B. Contenedor de la API (Servicio api)

  - Imagen Base: python:3.12-slim (imagen ligera oficial basada en Debian).
  - Entorno de ejecución: Controlado por el archivo Dockerfile. No expone
    puertos de manera pública al exterior de la red de Docker (usa la
    instrucción expose en el puerto 8000).
  - Variables de entorno: Consumidas desde un archivo local .env no versionado.

C. Contenedor del Proxy Inverso (Servicio caddy)

  - Imagen Base: caddy:2-alpine (imagen optimizada y segura).
  - Puertos Expuestos: 80:80 y 443:443 (atrapan todo el tráfico externo).
  - Volúmenes Persistentes:
      - caddy_data: Almacena de forma persistente los certificados generados por
        Let's Encrypt para evitar solicitarlos de nuevo en cada reinicio (lo que
        podría causar bloqueos por límites de uso).
      - caddy_config: Almacena la configuración interna de ejecución de Caddy.

3. Archivos de Configuración Clave en el Repositorio

Dockerfile

Define cómo se construye la imagen de la aplicación Python:

FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt
COPY . /app/
EXPOSE 8000
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]

docker-compose.yml

Coordina los servicios de la API y el proxy inverso:

services:
  api:
    build: .
    container_name: marina_api
    expose:
      - "8000"
    env_file:
      - .env
    restart: unless-stopped

  caddy:
    image: caddy:2-alpine
    container_name: caddy_proxy
    restart: unless-stopped
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./Caddyfile:/etc/caddy/Caddyfile
      - caddy_data:/data
      - caddy_config:/config
    depends_on:
      - api

volumes:
  caddy_data:
  caddy_config:

Caddyfile

Gestiona la resolución del proxy inverso y la generación SSL:

api.msarmengol.cloud {
    reverse_proxy api:8000
}

4. Guía de Mantenimiento Diario y Operaciones Básicas

Para interactuar con el servidor, primero debes acceder a él a través de la
terminal de tu Mac:

ssh ubuntu@51.210.46.249
cd marina-venture-os

1. ¿Cómo ver lo que pasa dentro de la aplicación? (Logs)

Docker aísla las salidas de consola. Para inspeccionar en tiempo real lo que
está registrando tu aplicación (peticiones recibidas, llamadas a APIs, errores
de inicialización):

  - Ver logs de todos los servicios (API y Caddy conjuntamente):
    sudo docker compose logs -f
  - Ver únicamente los logs de la API Python:
    sudo docker compose logs -f api
  - Nota: Para salir de la visualización de logs en tiempo real, presiona la
    combinación de teclas Ctrl + C.

2. ¿Cómo actualizar la aplicación cuando hagas cambios en GitHub?

Cuando realices cambios en tu código de forma local, el flujo estandarizado para
aplicarlos en producción de manera limpia es el siguiente:

1.  En tu máquina local, realiza el commit y el push de tus cambios a GitHub de
    la manera habitual:
    git push origin tu-rama
2.  Accede por SSH a tu VPS, ingresa a la carpeta del proyecto y descarga los
    cambios desde GitHub:
    git pull
3.  Reconstruye la imagen de Docker y levanta el contenedor actualizado. Docker
    detectará qué archivos han cambiado y actualizará el contenedor en segundo
    plano con una interrupción mínima:
    sudo docker compose up -d --build

4. ¿Cómo apagar o encender el servidor de Docker?

Si necesitas realizar labores de mantenimiento en el servidor o reiniciar los
procesos de los contenedores de forma controlada:

  - Detener la aplicación por completo (Apagado): Este comando apaga los
    contenedores de la API y de Caddy, liberando los puertos correspondientes.
    sudo docker compose down
  - Encender la aplicación (Encendido en segundo plano): Inicia todos los
    contenedores descritos en el archivo docker-compose.yml sin bloquear tu
    terminal actual.
    sudo docker compose up -d
  - Reiniciar un servicio específico (por ejemplo, solo la API): Útil si deseas
    refrescar la aplicación sin afectar la disponibilidad de Caddy:
    sudo docker compose restart api
