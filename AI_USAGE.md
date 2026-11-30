# Declaración de uso de IA — Parcial, Parte B (R9)

**Usuario de GitHub:** lucasirala-svg

## Herramienta y modo
- **Herramienta:** Claude (Anthropic), en la interfaz de chat de claude.ai.
- **Modo:** chat con ejecución de código en un entorno aislado. No usé un agente conectado a mi repositorio: los archivos me los entregó como adjunto y los copié yo.

## Qué le pedí
1. Que leyera el enunciado y los 4 casos públicos y armara el proyecto `parcial/` con el comando `tope evaluar`.
2. Que escribiera la regla R9 (suma de minutos de franjas activas + pedida, comparación contra `tope_horas * 60`).
3. Que propusiera casos propios pensando en los bordes de R9 (igual al tope, baja, varias franjas, minutos, tope 0).
4. No usé IA para la Parte A.

## Qué acepté y qué corregí
- Acepté: la separación en `regla.py` (lógica) y `cli.py` (entrada/salida), y comparar en minutos para no perder los 30 minutos de una franja como 19:30–21:00.
- Acepté los 11 casos propuestos porque cada uno apunta a un error concreto (`>=` en vez de `>`, contar bajas, usar solo la primera franja, ignorar minutos).
- Cambié / revisé: <!-- COMPLETAR: qué modificaste vos, p. ej. nombres de casos, valores, comentarios -->

## Cómo lo verifiqué
- Corrí los 4 casos públicos y los 11 propios con `verificar.py` y con `uv run tope evaluar <caso>`: todos coinciden con `esperado`.
- Probé mis casos contra versiones de R9 con errores a propósito (`>=`, contar bajas, solo primera franja de la inscripción, solo primera franja de la pedida, ignorar minutos) y cada error hizo fallar al menos un caso mío.
- Revisé a mano cada cuenta de los casos (por ejemplo 1 h 30 + 1 h 30 = 3 h, igual al tope de 3).
