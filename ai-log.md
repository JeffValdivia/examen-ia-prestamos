# Bitácora de IA

Esta bitácora registra cómo trabajaste con el agente durante el laboratorio: qué le pediste, qué propuso, qué decidiste y cómo lo comprobaste. No se evalúa cuánto código escribió la IA, sino tu criterio: por qué aceptaste, rechazaste o ajustaste cada propuesta. Agrega una entrada por cada paso del laboratorio, otra cada vez que deshagas un cambio del agente y otra por cada error que detectes.

## Plantilla

Copia este bloque para cada entrada nueva:

```markdown
### Entrada N

- **Fecha:** AAAA-MM-DD
- **Paso del laboratorio:** (por ejemplo: memoria del proyecto, plan, RED de devolver, GREEN de devolver, error detectado)
- **Prompt clave (literal):**
  > Pega aquí el prompt exacto que usaste.
- **Qué propuso el agente:** resumen en una o dos líneas.
- **Decisión:** aceptado / rechazado / ajustado. Por qué: ...
- **Cómo lo verifiqué:** tests (`python -m pytest`), reporte (`python reporte.py`), lectura del cambio...
```

## Ejemplo

### Entrada 1

- **Fecha:** el día del laboratorio
- **Paso del laboratorio:** memoria del proyecto (`/init`)
- **Prompt clave (literal):**
  > /init
- **Qué propuso el agente:** creó `AGENTS.md` con un resumen del proyecto, cómo ejecutarlo y una descripción de los archivos.
- **Decisión:** ajustado. Quité la descripción archivo por archivo, porque el agente la puede deducir leyendo el código. Agregué lo que no puede adivinar: que `catalogo.py` y `reporte.py` no se modifican, que los mensajes de error deben ser exactamente los del docstring y que nunca se cambia un test solo para que pase.
- **Cómo lo verifiqué:** leí el archivo completo antes de guardarlo y comprobé que los comandos que menciona funcionan: `python -m pytest` pasa los tests que vienen con el proyecto y `python reporte.py` muestra la tabla.

## Entradas del examen

### Entrada 1

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** memoria del proyecto (AGENTS.md)
- **Prompt clave (literal):**
  > Crea AGENTS.md con los comandos, archivos protegidos, solo biblioteca estándar, mensajes exactos, céntimos enteros y no cambiar tests para que pasen. Sin descripción archivo por archivo.
- **Qué propuso el agente:** un AGENTS.md corto con comandos (`python -m pytest`, `python reporte.py`) y reglas.
- **Decisión:** aceptado y ajustado: añadí la regla de TDD (RED antes de GREEN) y no subir `prestamos.json`. Sin descripción archivo por archivo porque el agente la deduce del código.
- **Cómo lo verifiqué:** ejecuté `python -m pytest` (10 passed) y `python reporte.py` (columnas en "pendiente").

### Entrada 2

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** plan
- **Prompt clave (literal):**
  > Lee prestamos.py y test_prestamos.py. Planifica devolver y calcular_multa con TDD, una función a la vez, con los casos límite de los docstrings. No asumas que el código provisto está libre de errores.
- **Qué propuso el agente:** 1) tests de devolver (ok, id inexistente, lista vacía, ya devuelto) → implementar; 2) tests de calcular_multa (antes, justo en la fecha límite, 1 día, 19, 20 = tope, 21, muchos días, no devuelto) → implementar. Detectó que `dias_de_atraso` tiene un posible off-by-one.
- **Decisión:** ajustado: exigí que los tests de error usen el mensaje exacto con `match="^...$"` y que la multa sea `int`. El bug se corrige en un commit `fix:` separado, sin tocar tests.
- **Cómo lo verifiqué:** revisé el plan contra los docstrings y las restricciones del README.

### Entrada 3

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** RED/GREEN de devolver y calcular_multa
- **Prompt clave (literal):**
  > Escribe solo los tests de devolver en test_devolver_multa.py y ejecútalos; deben fallar. No toques prestamos.py todavía.
  > Ahora implementa devolver con el mínimo código para que pasen. Luego repite el ciclo con calcular_multa.
- **Qué propuso el agente:** tests RED (4 fallos en devolver, 8 en calcular_multa) y luego implementaciones mínimas.
- **Decisión:** aceptado. Al intentar el commit RED de calcular_multa, el `git add` falló y el test quedó mezclado con el commit `fix:`; pedí rehacer los commits (`reset --soft`) para que el RED quede antes del fix y del GREEN.
- **Cómo lo verifiqué:** `python -m pytest` tras cada paso (RED: fallos esperados; GREEN: 22 passed) y `git log --oneline`.

### Entrada 4

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** error detectado
- **Prompt clave (literal):**
  > El test "devuelto justo en la fecha límite → multa 0" falla. ¿El error está en el test o en el código provisto? Compáralo con el docstring de dias_de_atraso.
- **Qué propuso el agente:** el error está en `dias_de_atraso`: usaba `<` y sumaba `+ 1`, así que devolver en la fecha límite daba 1 día (S/ 0.50) y todo atraso salía un día de más. El docstring dice 0 en la fecha límite y "límite 10, devolución 11 → 1".
- **Decisión:** aceptado: cambio a `<=` y quito el `+ 1`, en commit `fix:` propio. No se cambió ningún test.
- **Cómo lo verifiqué:** tests de límite (0, 50, 950, 1000, tope) en verde; `python reporte.py` muestra Lucía Mamani (devuelve el 16, límite 16) con 0 días y S/ 0.00, y Carlos Huamán con 1 día y S/ 0.50.

## Declaración de uso de IA

- **Modelo y proveedor:** Claude Opus 5.5 (Anthropic), usado mediante Claude Code.
- **Qué hizo la IA:** redactó AGENTS.md, propuso el plan, escribió los tests y las implementaciones de `devolver` y `calcular_multa`, y localizó el off-by-one de `dias_de_atraso`.
- **Qué hice yo:** dirigí el flujo (memoria, plan, RED antes de GREEN), fijé las restricciones, revisé cada cambio contra los docstrings, decidí corregir el código en vez del test, hice rehacer el orden de commits cuando falló uno y verifiqué con `python -m pytest` y `python reporte.py`. `renovar` (opcional) no se implementó por tiempo.
