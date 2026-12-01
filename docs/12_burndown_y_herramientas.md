# 12. El burndown y las herramientas
> Evidencia 2 · Ejercicio 4 · Temas 12, 13 y 14

## Parte A — El burndown del Sprint 2 · 🎩 SM

Archivo: [`burndown_sprint2.xlsx`](../burndown_sprint2.xlsx) · [historial de commits del archivo](https://github.com/frangmt046-lgtm/apartalo-lingo/commits/main/burndown_sprint2.xlsx) (7 commits: plan, días 1 a 8, cuatro actualizaciones del día 9 y la corrección de la capacidad)

![Burndown del Sprint 2](img/burndown_sprint2.png)

| Día | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ideal (h) | 17 | 15.1 | 13.2 | 11.3 | 9.4 | 7.6 | 5.7 | 3.8 | 1.9 | 0 |
| Real (h) | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 0 |

- **Perfil de Layton al que se parece:** **4. Not participating** (con una caída final).
- **Justificación con días concretos:** del día 1 (mié 11) al día 8 (vie 20) la línea real se quedó plana en 17 h: no avancé ninguna tarea del sprint. Es exactamente la forma de *Not participating* en la hoja «Perfiles». **Qué pasó, con honestidad:** trabajo de lunes a viernes y solo hago tareas en fin de semana (el profesor conoce mi caso). Todo el trabajo del sprint lo hice el **sábado 28 de noviembre**, después de la fecha de cierre (lun 23). Como la plantilla solo tiene 9 días, registré ese trabajo en la columna del día 9: ahí la línea cae de 17 a 0 de golpe. Las fechas reales están en el historial de commits (todos los ROJO/VERDE y las actualizaciones del burndown son del 28 nov). No es *Lying*: la línea real no copia la ideal; tampoco es *Expected*, porque no hubo avance diario.
- **Decisión del PO sobre el alcance (si aplica):** no hubo que recortar: las 17 h estimadas se terminaron y no apareció trabajo nuevo (no es *More complicated*). Pero como PO reconozco que con este perfil el riesgo era altísimo: si el día 9 algo salía mal, no había tiempo de negociar el alcance con Sofía.
- **Impedimento y qué hizo el SM:** el mismo del Sprint 1, el horario del trabajo, que no dejó bloques de tiempo entre semana para el proyecto. Como SM no lo escalé a tiempo (no avisé al PO a mitad del sprint, que habría sido lo correcto); lo que sí hice fue proteger el último día completo para el sprint y llevarlo a la retrospectiva con una acción concreta y más pequeña: bloques fijos de 1 h en el calendario (ver `14_cierre_v1.md`, Parte C).

## Parte B — Mi proyecto en otras herramientas

### Tabla de equivalencias

| Concepto | En mi GitHub Project | En TFS | En HP Agile Manager |
|---|---|---|---|
| Product backlog | Vista *Backlog* (tabla) del Project con los issues `historia` y `epica` | *Backlog* del equipo (Backlog items) | *Product Backlog* (Backlog → Release backlog) |
| Historia de usuario | Issue con el formulario "Historia de usuario" y etiqueta `historia` | Work item *Product Backlog Item* / *User Story* | *User Story* |
| Tarea | Lista `- [ ] tarea (h)` dentro del issue | Work item *Task* hijo de la historia, con *Remaining Work* | *Task* de la historia |
| Sprint / iteración | Campo de iteración **Sprint** (Sprint 1, Sprint 2) | *Iteration Path* (Sprint 1, Sprint 2) | *Sprint* dentro de un *Release* |
| Release (versión) | **No existe en el Project**: lo resolví con el tag `v1.0`, el *Release* de GitHub y `CHANGELOG.md` | *Release* (nodo padre de iteraciones) | *Release* (contiene sprints) |
| Capacidad del equipo | **No existe**: la llevé en una tabla (10.4) y en la hoja «Sprint» del Excel | Pestaña *Capacity* del sprint | *Team capacity* en la planeación del release |
| Tablero de tareas | Vista *Board* con columnas y límites WIP | *Task board* del sprint | *Sprint board* / *Task board* |
| Burndown | **No existe un burndown por horas**: lo llevé en `burndown_sprint2.xlsx` | Gráfica *Sprint burndown* (automática) | *Sprint burndown* (automático) |
| Velocidad esperada | **No existe**: la calculé con SQL (`consultas.sql`, `consultas_s2.sql`) | Gráfica *Velocity* y *Forecast* | *Expected velocity* del equipo |
| Tablero de indicadores (*dashboard*) | *Insights* del Project (gráficas por campo) | *Dashboards* con widgets | *Dashboard* con widgets |

Lo que no existe en alguna herramienta y cómo lo resolví: en GitHub Projects no hay capacidad, burndown por horas, velocidad ni releases dentro del Project. La capacidad y el burndown los llevé en Excel; la velocidad y las métricas con el script de SQLite sobre el `.tsv` exportado; la versión con un tag de git y el `CHANGELOG.md`. En TFS y HP Agile Manager todo eso viene integrado, pero ninguna de las dos se conecta tan directo con un repositorio de GitHub.

### Matriz de decisión para Apártalo

Pesos: el costo y las políticas pesan más porque es una startup y Sonrisa exige que **ningún dato de pacientes** viva en la herramienta; el propósito también, porque todos los equipos hacen Scrum.

| Criterio | Peso | Excel | Jira Cloud | Azure DevOps Services | GitHub Projects |
|---|:-:|:-:|:-:|:-:|:-:|
| Propósito (funciones de Scrum) | 20 | 2 | 5 | 5 | 4 |
| Políticas y seguridad | 20 | 2 | 4 | 4 | 4 |
| Equipos distribuidos | 15 | 2 | 5 | 5 | 5 |
| Costo y licencias | 20 | 5 | 3 | 4 | 5 |
| Soporte e integración | 15 | 1 | 4 | 4 | 5 |
| Curva de aprendizaje | 10 | 5 | 3 | 2 | 4 |
| **Puntaje ponderado** | **100** | **2.75** | **4.05** | **4.15** | **4.50** |

Operación de la opción ganadora (GitHub Projects):
(20×4 + 20×4 + 15×5 + 20×5 + 15×5 + 10×4) / 100 = (80 + 80 + 75 + 100 + 75 + 40) / 100 = **450 / 100 = 4.50**

Las otras: Excel (40+40+30+100+15+50)/100 = 2.75 · Jira (100+80+75+60+60+30)/100 = 4.05 · Azure DevOps (100+80+75+80+60+20)/100 = 4.15.

**Frase para el director:** *"Elijamos GitHub Projects: el código ya vive en GitHub, no pagamos otra licencia, el equipo de Guadalajara trabaja en el mismo lugar que el resto, y como los issues solo guardan historias y no datos de pacientes, cumplimos lo que pidió Sonrisa."*

**Riesgo:** GitHub Projects no trae capacidad, burndown por horas ni velocidad; con 4 equipos, llevarlo en Excel y scripts puede volverse inconsistente. Lo mitigamos con una plantilla única de Excel/SQL para todos los equipos y, si en 2 o 3 sprints no alcanza, reevaluamos Azure DevOps (que quedó a 0.35 puntos).
