# 13. Apártalo crece
> Evidencia 2 · Ejercicio 5 · Tema 10 · 🎩 SM de toda la empresa

## 13.1 La estructura

¿Figura 1, Figura 2 o una combinación? Por qué:

**Una combinación.** Uso la **Figura 2** arriba (dos backlogs que reportan a un *Product Manager*) porque el núcleo común y las apps de clientes tienen ritmos y prioridades distintos: el núcleo cuida que nada se rompa para las 8 apps, y las apps responden a lo que pide cada cliente. Debajo del Backlog de Apps uso la **Figura 1** (un backlog, varios equipos) porque solo hay 2 personas de producto: no alcanza para un PO por equipo, pero un solo backlog de apps, con las 8 apps como épicas, sí lo puede llevar una persona.

![Estructura de Apártalo](img/estructura_apartalo.png)

| Equipo | Integrantes (devs, testers, otros) | Backlog | PO | Qué construye |
|---|---|---|---|---|
| Núcleo | 6 devs, 2 testers, 1 DBA (9) | 1 · Núcleo común | Product Manager | API de reservas, pagos y cancelaciones que usan las 8 apps |
| Citas | 6 devs, 2 testers, 1 diseñador (9) | 2 · Apps | PO de Apps | Barbería Filo, Veterinaria Huellitas, Consultorio Sonrisa, Taller Pistón (citas con un profesional) |
| Espacios | 5 devs, 1 tester (6) | 2 · Apps | PO de Apps | Salas Común y Canchas La Cancha (renta de espacios por hora) |
| Membresías | 5 devs, 1 tester (6) | 2 · Apps | PO de Apps | Gimnasio Pulso y **Escuela de idiomas Lingo (mi variante)** (planes y paquetes de sesiones) |
| Compartidos | 1 diseñador, 1 DBA (2) | — | — | Apoyan a Espacios y Membresías |
| Producto | Product Manager, PO de Apps (2) | — | — | Visión, prioridades y los dos backlogs |

Total: 9 + 9 + 6 + 6 + 2 + 2 = **34 personas** (22 devs, 6 testers, 2 DBA, 2 diseñadores, 2 de producto).

¿Hay *Product Manager*? **Sí**: la persona de producto 1. Es dueña de la visión de toda la plataforma, decide qué entra al núcleo cuando dos clientes piden cosas que chocan y es PO del Backlog del Núcleo. La persona de producto 2 es PO del Backlog de Apps y le reporta.

**Para que cada cliente sienta que tiene su propio equipo:** cada app es una épica con un desarrollador "referente" fijo (Lingo tiene el suyo en Membresías), su propia etiqueta en el tablero y su cliente invitado a la revisión del sprint de su equipo.

## 13.2 Los tamaños, justificados

- **Regla de Deloitte 1 (más de 10 se divide):** ningún equipo pasa de 10 (9, 9, 6 y 6). Con 34 personas y máximo 10 por equipo se necesitan al menos 4 equipos, por eso no son 3.
- **Regla de Deloitte 2 (un par de testers por cada 4 o 5 desarrolladores):** Núcleo y Citas sí la cumplen (2 testers para 6 devs, lo más cerca posible). Con solo 6 testers para 22 devs la regla pediría unos 9 o 10, así que **no alcanza para todos**: Espacios y Membresías tienen 1 tester cada uno, y los dos trabajan **en par entre ambos equipos** (cada uno revisa las pruebas del otro). Lo compenso con TDD: los devs escriben sus pruebas unitarias y de aceptación, como hice en Lingo.
- **Otra cifra del Tema 10:** el tamaño recomendado de un equipo Scrum de **7 ± 2 personas** (de 5 a 9): los cuatro equipos quedan dentro (9, 9, 6, 6).
- **Qué hago con los 2 DBA y los 2 diseñadores:** como no alcanzan para los 4 equipos, los pongo donde más se necesitan y comparto el resto:
  - 1 DBA **dentro del Núcleo**, porque ahí vive el modelo de datos de reservas y pagos; el otro DBA es **compartido** por las apps y entra a pedido (tarjeta en el tablero, con prioridad del PO de Apps).
  - 1 diseñador **dentro de Citas** (4 apps con mucha pantalla) y el otro **compartido** entre Espacios y Membresías. El Núcleo no lo necesita porque es una API sin pantallas.
  - Los compartidos van a la planeación de los equipos que los usan y al Scrum de scrums, para que su carga se vea.

## 13.3 Scrum de scrums

- **Quién va:** un representante de cada equipo (normalmente un desarrollador que rota cada sprint), el Product Manager, el PO de Apps y el DBA compartido cuando hay cambios de datos. Lo facilito yo como SM de la empresa.
- **Cada cuánto:** martes y jueves, 15 minutos, después de las juntas diarias de los equipos; y una sesión más larga al planear cada sprint.
- **Qué se coordina:** dependencias entre equipos (sobre todo cambios al núcleo), impedimentos que un equipo no puede resolver solo, integración de versiones y el uso de los compartidos (DBA y diseñador).
- **Ejemplo con el cambio de mi cliente:** Sofía pidió **grupos de hasta 6 personas** y un **paquete de 5 sesiones** (#24), y en el Sprint 2 programamos que **un paquete solo se reprograma 3 veces** (R3). Si el núcleo hoy limita una reserva a 4 personas y el catálogo de pagos solo conoce el paquete de 10, Membresías no puede hacerlo solo: hay que cambiar el **cupo máximo por reserva** y agregar un **tipo de producto "paquete de N sesiones"** en el núcleo. Ese cambio afecta a **Salas Común y La Cancha** (que usan el cupo para el tamaño de la sala o del equipo), a **Gimnasio Pulso** (que vende planes y su nuevo plan Estudiante) y a las cancelaciones de todas las apps (R3). En el Scrum de scrums el representante de Membresías lo presenta, el Núcleo dice cuándo lo puede hacer, Espacios y Pulso confirman que el cambio no les rompe nada, y el Product Manager decide la prioridad en el Backlog del Núcleo.

## 13.4 La colaboración, con mis datos

| Medición | Operación | Resultado |
|---|---|---|
| Velocidad del periodo, Sprint 1 | entregados ÷ comprometidos = 8 ÷ 8 | **1.00** |
| Velocidad del periodo, Sprint 2 | entregados ÷ comprometidos = 7 ÷ 7 | **1.00** |
| Velocidad del periodo completo | Σ entregados ÷ Σ comprometidos = (8 + 7) ÷ (8 + 7) = 15 ÷ 15 | **1.00** |
| PO–cliente (0 a 10) | — | **7** |
| Equipo–cliente (1 a 10) | — | **5** |

Justificación de las calificaciones de mi cliente (como las pondría Sofía):
- **PO–cliente = 7:** el PO tomó su aviso del 9 de noviembre, lo convirtió en una historia (#24) con criterios claros y lo entregó en el mismo sprint sin romper lo que ya cobraba. Le quita puntos que en todo el sprint Sofía no supo nada hasta el final, y que el prototipo de Figma que se le iba a mostrar todavía no tiene el paquete de 5.
- **Equipo–cliente = 5:** el equipo cumplió todo lo comprometido (velocidad 1.0), pero Sofía no vio ningún avance durante el sprint: el burndown estuvo plano y todo llegó de golpe, incluso después de la fecha de cierre. Para ella eso se siente como incertidumbre, aunque el resultado sea bueno.

**La relación más débil y qué cambiaría primero:** la **equipo–cliente**. La velocidad es buena porque me comprometo con poco, pero el cliente no ve el trabajo mientras ocurre. Lo primero que cambiaría es **mostrarle avance a mitad del sprint** (una mini demo el día 5 con lo que ya esté en verde) y avanzar en bloques diarios pequeños, para que el burndown baje poco a poco y no de golpe.

## 13.5 Las estrategias

| Característica | ¿La protege mi diseño? | Cómo |
|---|---|---|
| Equipos pequeños | Sí | Ningún equipo pasa de 10 y todos están en 7 ± 2 (9, 9, 6, 6). |
| Equipos multifuncionales | Sí | Cada equipo tiene devs y testers (y diseñador o DBA donde más se necesita), así puede terminar una historia de principio a fin sin esperar a otro departamento. |
| Coordinación entre equipos | Sí | El Scrum de scrums dos veces por semana y un Product Manager que decide cuando el núcleo y una app chocan. |
| Un PO disponible para cada equipo | No del todo | Con 2 personas de producto, el PO de Apps atiende a 3 equipos y 8 clientes, y puede volverse cuello de botella. **Cómo reduzco el riesgo:** cada app tiene un desarrollador referente que hace de *proxy* del PO para dudas del día a día, los clientes asisten directamente a la revisión de su app, y si el PO de Apps no alcanza a refinar a tiempo, la primera contratación de la empresa sería otra persona de producto para dividir el Backlog de Apps en dos. |

