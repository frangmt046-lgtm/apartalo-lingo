# 14. Cierre de la versión 1.0
> Evidencia 2 · Ejercicio 6 · Temas 4 y 11

## Parte A — Métricas: Sprint 1 contra Sprint 2

Fecha de la segunda fotografía (`metricas/tablero_s2.tsv`): 30 nov 2026. Inicio y Terminado de las historias del Sprint 2 tienen la fecha real en que se hizo el trabajo (28 nov), no la fecha de cierre del sprint. La primera fotografía, [`metricas/tablero.tsv`](../metricas/tablero.tsv), se queda intacta.

Comando:

```bash
python metricas/cargar_tablero.py metricas/tablero.tsv metricas/tablero_s2.tsv --sql metricas/consultas_s2.sql
```

Consultas: [`metricas/consultas_s2.sql`](../metricas/consultas_s2.sql)

| Consulta | Resultado |
|---|---|
| a) Comprometidos y entregados de cada sprint | Sprint 1: 8 comprometidos / 8 entregados · Sprint 2: 7 / 7 |
| b) Velocidad del periodo de cada sprint y del periodo completo | Sprint 1: 1.0 · Sprint 2: 1.0 · Periodo completo: 1.0 |
| c) Tiempo de ciclo promedio de cada sprint | Sprint 1: 1.0 día · Sprint 2: 0.0 días |
| d) Historias que pasaron del Sprint 1 al Sprint 2 | Ninguna (0 filas; la comprobación `COUNT(*)` da 0) |
| e) Puntos que quedan y sprints que faltan | 124 puntos ÷ 7 (velocidad del Sprint 2) = 17.71 → **18 sprints** |

Salida completa:

```text
sprint   | comprometidos | entregados
---------+---------------+-----------
Sprint 1 | 8             | 8
Sprint 2 | 7             | 7

sprint           | velocidad_periodo
-----------------+------------------
Sprint 1         | 1.0
Sprint 2         | 1.0
Periodo completo | 1.0

sprint   | tiempo_ciclo_dias
---------+------------------
Sprint 1 | 1.0
Sprint 2 | 0.0

titulo | puntos | estado_s1 | estado_s2
-------+--------+-----------+----------

historias_que_pasaron
---------------------
0

puntos_que_quedan | velocidad_s2 | sprints_exactos | sprints_que_faltan
------------------+--------------+-----------------+-------------------
124               | 7            | 17.71           | 18
```

**Interpretación:**
**Velocidad por sprint:**

![Velocidad por sprint](img/velocidad_por_sprint.png)

**El product backlog antes y después del Sprint 2:**

| | Antes del Sprint 2 | Después del Sprint 2 |
|---|---|---|
| Historias liberadas | #1, #3 (8 puntos) | #1, #3, #24, #6, #22 (15 puntos) |
| Historias nuevas | — | #24 (cambio del cliente, entró y salió en el sprint), #25 (para el Sprint 3) |
| Puntos sin liberar (sin la épica Won't) | 123 (incluye #6; #22 todavía no tenía puntos) | 124 (incluye la nueva #25) |

- **¿Mejoré del Sprint 1 al Sprint 2?** En cumplimiento me mantuve (1.0 en los dos), pero en puntos entregué uno menos (8 → 7) porque la carga máxima bajó y me comprometí con menos. Sí mejoré en calidad: pasé de 27 a 55 pruebas y la regresión del cambio la atrapó la suite antes de tocar el código. El tiempo de ciclo de 0 días **no es una mejora real**: las tres historias empezaron y terminaron el último día, que es lo mismo que muestra el burndown plano. Lo sano sería un ciclo corto pero repartido en el sprint.
- **¿El pronóstico del Ejercicio 2 se parece al de la consulta e)? ¿Por qué?** Sí: en el Ejercicio 2 pronostiqué unos **18 sprints** contando las Could, y la consulta da **18**. Llegan por caminos distintos: el del Ejercicio 2 usa 8 puntos por sprint pero desperdicia capacidad en cada corte (sprints de 4 o 5 puntos cuando la siguiente historia no cabe); la consulta usa 7 puntos y divide todo de corrido, sin cortes, y además ya cuenta la historia nueva del Sprint 3 (#25, 3 puntos). Los dos son optimistas en algo: las historias de 13 y 21 puntos todavía hay que dividirlas, y al dividirlas casi siempre crecen.

## Parte B — Revisión del Sprint 2 · 🎩 PO

| Historia | ¿Cumple sus criterios? | ¿Aceptada? | Evidencia |
|---|---|---|---|
| [#24](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/24) Paquete de 5 y grupales de 2 a 6 | Sí: paquete de 5 = $1 450; grupales de 2 a 6 a $190 por persona; 1 y 7 personas se rechazan; lo anterior sigue igual | ✅ Sí | VERDE [b304504](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/b304504) · `tests/aceptacion/test_aceptacion_total_compra.py` (10 en verde) |
| [#6](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/6) Limitar reprogramaciones de un paquete (R3) | Sí: con 0 a 2 reprogramaciones se permite, con 3 o más no; entradas inválidas lanzan `ValueError` | ✅ Sí | [a378f0d](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/a378f0d) · `tests/aceptacion/test_aceptacion_reprogramacion_paquete.py` (4 en verde) |
| [#22](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/22) RNF: Entradas inválidas | Sí: el 100 % de las entradas inválidas nuevas se rechaza con mensaje y la app sigue funcionando | ✅ Sí | [036eb7f](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/036eb7f) · `pytest -m rnf` → 15 passed |

Salida final: `pytest` → **55 passed**.

**Reacción de mi cliente → historia nueva para el Sprint 3:** [#25](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/25)

> Sofía, al ver el paquete de 5 funcionando: *"¡Eso es justo lo que necesitaba! Pero muchos van a empezar con el de 5 y a la mitad van a querer el de 10. ¿Pueden pasarse pagando solo la diferencia?"*

→ **HU #25: Pasar del paquete de 5 al de 10 pagando la diferencia.** Como alumno, quiero cambiar mi paquete de 5 al de 10 pagando solo la diferencia ($2 700 − $1 450 = $1 250), para no perder lo que ya pagué. Criterios: (1) el cambio cuesta $1 250; (2) las sesiones ya tomadas y las reprogramaciones usadas se conservan; (3) solo se puede mientras al paquete de 5 le quede al menos una sesión. Prioridad Should, 3 puntos.

## Parte C — Retrospectiva del Sprint 2 · 🎩 SM

- **¿Funcionaron las acciones del Sprint 1?**
  1. *Trabajar 4 horas diarias* — **no funcionó**, y no era realista: trabajo de lunes a viernes y solo puedo hacer tareas en fin de semana. El burndown quedó plano 8 días y todo se hizo en un solo fin de semana, después de la fecha de cierre.
  2. *Aumentar la cantidad de pruebas pytest* — **sí funcionó**: de 27 a 55 pruebas, y gracias a ellas el cambio del cliente se hizo sin romper R1 ni R2.
- **¿Qué salió bien?** El TDD: el ROJO del cambio mostró exactamente qué se rompía (incluso un caso que no predije en la tabla FIT), R3 salió con 4 ciclos ROJO → VERDE y un refactor, y se cumplió el 100 % de lo comprometido.
- **¿Qué hay que mejorar?** El ritmo y la fecha: hacer todo en una sola jornada es riesgoso (sin margen para negociar alcance), el cliente no ve avance y terminé después del cierre del sprint. También avisar al PO (y al profesor) cuando el impedimento del horario aparece, no al final.
- **Acciones para un Sprint 3:**
  1. **Planear con mis días reales:** comprometerme solo con lo que cabe en los **dos fines de semana** que caen dentro del sprint (no en uno solo), repartir las tareas entre ambos y actualizar el burndown al cerrar cada jornada. Meta: que la línea real baje en al menos 2 momentos del sprint y terminar antes de la fecha de cierre.
  2. **Mini demo para el cliente al terminar el primer fin de semana** con lo que ya esté en verde, para subir la relación equipo–cliente.

## Parte D — La versión 1.0 · 🎩 desarrollador

- [`CHANGELOG.md`](../CHANGELOG.md) actualizado con v0.1 (Sprint 1) y v1.0 (Sprint 2).
- Tag: `v1.0` → [Tags del repositorio](https://github.com/frangmt046-lgtm/apartalo-lingo/tags)
