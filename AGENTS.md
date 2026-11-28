# AGENTS.md

## Comandos
- Tests: `python -m pytest`
- Reporte: `python reporte.py`

## Reglas
- No modificar `catalogo.py` ni `reporte.py` (archivos protegidos).
- Solo biblioteca estándar de Python; pytest solo para tests. No añadir dependencias.
- Los mensajes de error deben ser exactamente los de los docstrings.
- El dinero se maneja en céntimos enteros (nunca float).
- Nunca cambiar un test para que pase: si un test falla, se corrige el código.
- TDD: un commit RED (`test:`) antes de cada GREEN (`feat:`/`fix:`), una función a la vez.
- No subir `prestamos.json`.
