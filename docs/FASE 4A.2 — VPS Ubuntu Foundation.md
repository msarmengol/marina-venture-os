
## Objetivo

Desplegar Marina Venture OS fuera del portátil local siguiendo la filosofía:

> Simple, robusto y desplegable.

Resultado esperado:

```text
Marina Venture OS operativo 24x7
en una VPS Ubuntu accesible por red.
```

---

# Arquitectura objetivo

## Versión mínima (objetivo inicial)

```text
Internet
    │
    ▼
Firewall (UFW)
    │
    ▼
Uvicorn
    │
    ▼
FastAPI
    │
    ▼
ChiefOfStaffAgent
    │
    ▼
OpenAI API
```

Objetivo:

- Mantener la arquitectura sencilla.
    
- Reducir puntos de fallo.
    
- Facilitar el aprendizaje de despliegue.
    

---

# Componentes previstos

## Sistema Operativo

```text
Ubuntu Server 24.04 LTS
```

---

## Usuario

```text
marina
```

Usuario no root para operación diaria.

---

## Firewall

```text
UFW
```

Puertos previstos:

|Puerto|Uso|
|---|---|
|22|SSH|
|8000|FastAPI (fase inicial)|

---

## Runtime Python

```text
Python 3.12+
venv
```

---

## Aplicación

```text
Marina Venture OS
```

Repositorio Git:

```text
github.com/...
```

---

## Variables de entorno

Archivo:

```text
.env
```

Ejemplo:

```env
OPENAI_API_KEY=xxxxxxxx

OPENAI_MODEL=gpt-4.1-mini
```

---

# Estructura esperada

```text
/home/marina/

└── marina_venture_os/
    ├── agents/
    ├── tools/
    ├── memory/
    ├── prompts/
    ├── logs/
    ├── api.py
    ├── requirements.txt
    ├── .env
    └── venv/
```

---

# Checklist de despliegue

## Preparación VPS

-  Crear VPS Ubuntu
    
-  Obtener IP pública
    
-  Acceso SSH inicial
    
-  Actualizar sistema
    

---

## Seguridad básica

-  Crear usuario no root
    
-  Configurar sudo
    
-  Deshabilitar login root SSH (opcional)
    
-  Activar firewall UFW
    

---

## Entorno Python

-  Instalar Python
    
-  Instalar venv
    
-  Instalar Git
    
-  Clonar repositorio
    

---

## Aplicación

-  Crear entorno virtual
    
-  Instalar requirements.txt
    
-  Configurar .env
    
-  Verificar arranque local
    

---

## Servicio persistente

-  Crear servicio systemd
    
-  Arranque automático al reiniciar
    
-  Verificar logs
    

---

## Validación

-  GET /health
    
-  POST /chat
    
-  Tool datetime
    
-  Logs correctos
    

---

# Arquitectura futura (no incluida en esta fase)

## Próxima evolución

```text
Internet
    │
    ▼
Firewall (UFW)
    │
    ▼
Nginx
    │
    ▼
Uvicorn
    │
    ▼
FastAPI
    │
    ▼
ChiefOfStaffAgent
```

Añadirá:

- Reverse proxy.
    
- HTTPS.
    
- Dominio público.
    
- Certificados SSL.
    

---

# Criterio de finalización de la fase

La FASE 4A.2 se considerará completada cuando:

- Marina Venture OS arranque automáticamente tras reiniciar la VPS.
    
- El endpoint `/health` responda correctamente.
    
- El endpoint `/chat` funcione desde una máquina externa.
    
- No sea necesario mantener el portátil encendido.
    

Versión objetivo:

```text
v0.5.x
```