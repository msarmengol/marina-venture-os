## Estrategia Git


Objetivo:
preservar visualmente en Git Graph y GitHub Network
la historia de cada fase del proyecto.

- main representa la versión estable.
- Desarrollo siempre en ramas feature.
- Crear rama feature para cada fase.
- Desarrollar únicamente en esa rama.
- Cerrar fase con tag oficial.
- Integrar en main mediante:

git merge --no-ff

- Conservar la rama hasta validar el cierre.

# Convención Git — Cierre de Fases Marina Venture OS (ejemplo para la FASE 4A)

## Flujo estándar de integración

| Comando                                                                             | Qué hace                                                                                                               | Qué cambia                                                                                          |
| ----------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `git status`                                                                        | Muestra el estado actual del repositorio (archivos modificados, sin seguimiento y rama activa).                        | No modifica nada.                                                                                   |
| `git checkout main`                                                                 | Cambia a la rama `main`.                                                                                               | Mueve el directorio de trabajo al último estado local de `main`.                                    |
| `git pull origin main`                                                              | Descarga y aplica los cambios de `main` desde GitHub.                                                                  | Sincroniza la rama local `main` con `origin/main`.                                                  |
| `git merge --no-ff feature/fase-4a-fastapi -m "Merge FASE 4A - FastAPI Foundation"` | Integra en `main` todo el trabajo realizado en la rama de la fase, creando siempre un commit de integración explícito. | Crea un commit de merge aunque Git pudiera hacer fast-forward, preservando el histórico de la fase. |
| `git tag -a v0.5.0 -m "Release v0.5.0 - FastAPI Foundation"`                        | Crea una etiqueta anotada para marcar oficialmente la release.                                                         | Añade una referencia permanente al commit de cierre de la versión.                                  |
| `git push origin main`                                                              | Sube la rama `main` a GitHub.                                                                                          | Publica el merge de la fase en el repositorio remoto.                                               |
| `git push origin v0.5.0`                                                            | Sube la etiqueta `v0.5.0` a GitHub.                                                                                    | Publica oficialmente la release para que quede disponible en remoto.                                |

---

## Convención oficial Marina Venture OS

Los cierres de fase se integrarán en `main` mediante:

```bash
git merge --no-ff <rama-fase>
```

para conservar en el historial los límites funcionales de cada fase del proyecto y facilitar:

* Auditoría técnica.
* Seguimiento de versiones.
* Revisión arquitectónica.
* Análisis histórico del proyecto.

La evolución podrá visualizarse mediante:

```bash
git log --graph --oneline --decorate
```

---

## Requisitos de cierre de fase

Toda fase cerrada deberá quedar identificada por:

* Un commit de merge explícito.
* Un tag de versión (`vX.Y.Z`).
* Un documento de cierre oficial de fase.
* Actualización del roadmap oficial del proyecto.

---

## Ejemplo real — FASE 4A

```bash
git checkout main

git pull origin main

git merge --no-ff feature/fase-4a-fastapi \
  -m "Merge FASE 4A - FastAPI Foundation"

git tag -a v0.5.0 \
  -m "Release v0.5.0 - FastAPI Foundation"

git push origin main

git push origin v0.5.0
```
