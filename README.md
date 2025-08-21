# Plantilla — Proyecto Python (Git + Workflows)

Plantilla mínima para proyectos de análisis (Python/Jupyter/Excel) con:
- `TASKS.md` autogenerado desde Issues con etiqueta `task` (GitHub Actions)
- Notas de *release* automáticas (Release Drafter)
- `.gitignore` para Python/Jupyter
- `requirements.txt` para dependencias
- Estructura `src/` para el código

## Uso rápido
1. Sube estos archivos a tu repo (mismas rutas).
2. Ve a **Actions** y habilita los workflows si te lo pide.
3. En **Issues → Labels**, crea un label llamado `task`.
4. Crea tu primera Issue con el label `task`.
5. En **Actions → tasks-md → Run workflow** para generar `TASKS.md`.

> Nota: el cron de GitHub usa **UTC**. La plantilla está a las 06:10 UTC (≈ 08:10 en Europa/Madrid en verano). Ajusta si quieres.

## Estructura
