# Marina Venture OS

## Manual de Arranque Local (v0.5.0)

### Objetivo

Iniciar Marina Venture OS en entorno local para pruebas y desarrollo.

Estado actual del proyecto:

- FastAPI operativo.
    
- Swagger UI operativo.
    
- ToolManager operativo.
    
- Memoria persistente activa.
    
- Endpoint `/health`.
    
- Endpoint `/chat`.
    

---

# 1. Abrir VS Code

Abrir VS Code.

Menú:

```text
File → Open Folder
```

Seleccionar:

```text
marina_venture_os/
```

---

# 2. Abrir Terminal

En VS Code:

```text
Terminal → New Terminal
```

Comprobar que estamos en:

```bash
pwd
```

Debe mostrar algo similar a:

```text
.../marina_venture_os
```

---

# 3. Activar entorno virtual

Mac/Linux:

```bash
source venv/bin/activate
```

Resultado esperado:

```text
(venv)
```

al inicio de la línea de comandos.

---

# 4. Verificar rama Git

Comprobar rama activa:

```bash
git branch
```

Resultado esperado:

```text
* main
```

o

```text
* feature/...
```

según la fase en desarrollo.

---

# 5. Actualizar repositorio (opcional)

```bash
git pull
```

---

# 6. Verificar dependencias

Si es necesario:

```bash
pip install -r requirements.txt
```

Normalmente no será necesario.

---

# 7. Verificar variables de entorno

Comprobar existencia de:

```text
.env
```

Debe contener al menos:

```env
OPENAI_API_KEY=...
```

---

# 8. Arrancar la API

Desde la raíz del proyecto:

```bash
uvicorn api:app --reload
```

Resultado esperado:

```text
INFO: Uvicorn running on http://127.0.0.1:8000
```

---

# 9. Verificar Health Check

Abrir navegador:

```text
http://127.0.0.1:8000/health
```

Resultado esperado:

```json
{
  "status": "ok",
  "service": "Marina Venture OS",
  "phase": "4A"
}
```

---

# 10. Abrir Swagger

Abrir:

```text
http://127.0.0.1:8000/docs
```

Desde Swagger pueden ejecutarse pruebas sobre todos los endpoints disponibles.

---

# 11. Probar conversación

Endpoint:

```text
POST /chat
```

Payload:

```json
{
  "message": "¿Qué hora es?"
}
```

Resultado esperado:

```json
{
  "response": "..."
}
```

---

# 12. Detener la API

En la terminal donde se ejecuta Uvicorn:

```text
CTRL + C
```

---

# Resolución rápida de problemas

## Error de entorno virtual

```bash
source venv/bin/activate
```

---

## Error de dependencias

```bash
pip install -r requirements.txt
```

---

## Error OpenAI

Verificar:

```text
.env
```

y la variable:

```env
OPENAI_API_KEY
```

---

## Puerto ocupado

Arrancar en otro puerto:

```bash
uvicorn api:app --reload --port 8001
```

---

# Comandos frecuentes

## Estado Git

```bash
git status
```

## Ver ramas

```bash
git branch -a
```

## Ver historial

```bash
git log --oneline --decorate -10
```

## Ejecutar API

```bash
uvicorn api:app --reload
```

## Activar entorno virtual

```bash
source venv/bin/activate
```

---

Versión del documento:

```text
Marina Venture OS
Manual Operativo Local
v0.5.0
```