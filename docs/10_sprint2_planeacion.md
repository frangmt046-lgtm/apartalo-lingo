# 10. Planeación del Sprint 2 (11 – 23 nov 2026)
> Evidencia 2 · Ejercicio 2 · Temas 4, 7, 13 y 14
> 🎩 SM facilita · 🎩 PO presenta · 🎩 desarrollador se compromete

## 10.1 Cierre del Sprint 1 en números

| Dato | Valor |
|---|---|
| Puntos comprometidos en el Sprint 1 | 8 (#1 = 3, #3 = 5) |
| Puntos entregados (mi velocidad real) | **8** |

Fuente: consultas a) y b) de `docs/08_metricas.md`.

**Historias que no terminé y pasan al Sprint 2:**

| Historia | Puntos | Por qué no terminó |
|---|---|---|
| — | 0 | Ninguna: #1 y #3 se liberaron en el Sprint 1 (100 % de cumplimiento). No hay trabajo que pase de sprint. |

## 10.2 Carga máxima actualizada

- Las dos últimas velocidades de referencia de mi variante: **20 y 16** (de 18, 20 y 16)
- Mi velocidad real del Sprint 1: **8**
- **Operación:** ( 20 + 16 + 8 ) ÷ 3 = 14.67 ; 14.67 ÷ 2 = **7.33 → 7 puntos**
- **Carga máxima en la Evidencia 1:** 9 · **Ahora:** 7
- ¿Qué cambia? Al meter un dato propio (8, mucho menor que las referencias) la carga máxima baja de 9 a 7. Ahora #11 Registrar mi disponibilidad (8) y #19 Compra desde el horario (8) también rebasan la carga máxima y habrá que dividirlas antes de llevarlas a un sprint, igual que #5, #14 y #15.

## 10.3 Objetivo y compromiso

**Objetivo del sprint:** *Que Sofía pueda vender el paquete de 5 sesiones y grupos de hasta 6 personas sin romper lo que ya cobra, y que los paquetes no se puedan reprogramar más de 3 veces.*

| Historia | Tipo (cambio, R3, RNF, pendiente del Sprint 1, otra) | Puntos | Horas de sus tareas |
|---|---|---|---|
| [#24](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/24) Paquete de 5 sesiones y grupales de 2 a 6 | Cambio del cliente (R1) | 3 | 4 |
| [#6](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/6) Limitar reprogramaciones de un paquete | R3 | 2 | 6 |
| [#22](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/22) RNF: Entradas inválidas | RNF | 2 | 3 |
| — Documentación del sprint (docs 11–14, CHANGELOG, métricas) | Otra (trabajo del sprint) | — | 4 |
| Pendiente del Sprint 1 | — | 0 | 0 |
| **Total** | | **7** | **17** |

7 puntos ≤ mi velocidad real (8), y ninguna historia rebasa la carga máxima de 7.

Tareas (también están como lista dentro de cada issue):

| Issue | Tarea | Actividad | Horas |
|---|---|---|:-:|
| #24 | Actualizar `.feature` y tabla FIT antes/después | Documentación | 1 |
| #24 | Pruebas de aceptación del cambio (ROJO) | Pruebas | 1 |
| #24 | Cambiar `total_compra()` (VERDE) | Desarrollo | 1 |
| #24 | Pruebas unitarias del paquete de 5 y de 6/7 personas | Pruebas | 1 |
| #6 | Decisiones de PO y criterios de R3 | Documentación | 1 |
| #6 | TDD de `puede_reprogramar_paquete()` (3+ ciclos) | Desarrollo | 3 |
| #6 | `.feature` de R3 y prueba de aceptación | Pruebas | 2 |
| #22 | Pruebas `rnf` de las entradas inválidas nuevas | Pruebas | 2 |
| #22 | Actualizar la DoD y el issue #22 | Documentación | 1 |
| — | Documentación del sprint (docs 11–14, CHANGELOG) | Documentación | 4 |

## 10.4 Capacidad (como la pestaña *Capacity* de TFS)

| Actividad | Horas por día | Días hábiles | Días libres | Capacidad (h) | Trabajo asignado (h) | ¿Verde o rojo? |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Desarrollo | 2 | 9 | 7 | 4 | 4 | 🟢 Verde |
| Pruebas | 3 | 9 | 7 | 6 | 6 | 🟢 Verde |
| Documentación | 4 | 9 | 7 | 8 | 7 | 🟢 Verde |
| **Total** | **9** | | | **18** | **17** | 🟢 Verde |

Capacidad = horas por día × (días hábiles − días libres). Ejemplo: Desarrollo = 2 × (9 − 7) = 4 h.

Mis días libres y por qué: **7 de los 9 días hábiles**. Trabajo de lunes a viernes y solo puedo hacer tareas en fin de semana (el profesor conoce mi situación), así que entre semana no avanzo en el proyecto. Cuento 2 jornadas largas de 9 h, que equivalen a mis días de fin de semana. Por eso la acción de la retrospectiva ("4 horas diarias") no es realista para mí: la reemplazo por jornadas de fin de semana.

Si quedó algo en rojo, qué negocié como PO: nada quedó en rojo, pero Desarrollo y Pruebas quedan exactas (4 de 4 h y 6 de 6 h): cualquier imprevisto las pone en rojo. Si pasa, la primera en salir sería la revisión del glosario y del prototipo de Figma (se queda como "revisar" en el análisis de impacto) y, después, el RNF #22 regresaría al backlog.

## 10.5 La retrospectiva del Sprint 1, aplicada

| Acción de la retrospectiva del Sprint 1 | Qué hice en este sprint | Dónde se ve (enlace) |
|---|---|---|
| 1. Trabajar 4 horas diarias | **No la cumplí**: entre semana trabajo y no puedo avanzar. En la capacidad la cambié por 2 jornadas de fin de semana (10.4), y aun así todo el trabajo se hizo en un solo fin de semana. Se ve en la línea plana del burndown. | [burndown](12_burndown_y_herramientas.md) · [`burndown_sprint2.xlsx`](../burndown_sprint2.xlsx) |
| 2. Aumentar la cantidad de pruebas pytest | Pasé de 27 a 55 pruebas: nuevas unitarias y de aceptación del cambio, R3 completa con TDD y nuevas pruebas `rnf`. | [tests/](../tests) · [11_tdd_sprint2.md](11_tdd_sprint2.md) |

## 10.6 Pronóstico (Figura 7 del Tema 14)

Velocidad con la que pronostico: **8 puntos por sprint** (mi velocidad real del Sprint 1).

Backlog restante en orden de prioridad (sin #1, #3, ni lo comprometido en el Sprint 2). Corto el sprint cuando la siguiente historia ya no cabe en 8 puntos:

| Sprint | Historias (en orden de prioridad) | Puntos |
|---|---|:-:|
| Sprint 3 | #2 Agendar sesión (2), #4 Revisar citas (3) — *corte: #8 ya no cabe* | 5 |
| Sprint 4 | #8 Comprar un paquete de 10 (5) — *corte: #9 ya no cabe* | 5 |
| Sprint 5 | #9 Reservar una sesión grupal (5) | 5 |
| Sprint 6 | #11 Registrar mi disponibilidad (8) *(rebasa la carga máxima: dividir antes)* | 8 |
| Sprint 7 | #13 Elegir el idioma (2), #7 Ver cuántas sesiones me quedan (2) — *corte: #12 ya no cabe* | 4 |
| Sprint 8 | #12 Recibir aviso cuando un alumno cambia su sesión (5) | 5 |
| Sprint 9 | #18 Visualización del calendario (5) | 5 |
| Sprint 10 | #19 Compra desde el horario (8) *(dividir antes)* | 8 |
| Sprints 11–12 | #5 Enviar recordatorios (13) *(dividir en 2)* | 13 |
| Sprints 13–20 | Could: #14 (21), #15 (21), épica #16 (21) *(hay que dividirlas)* | 63 |

**Sprints que faltan para vaciar el backlog:** las Must y Should se vacían en **10 sprints** (Sprint 3 al 12); contando las Could, unos **18 sprints**. La épica #17 es Won't, y #20, #21 y #23 todavía no tienen puntos, así que no entran al pronóstico.
