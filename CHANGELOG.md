# Registro de cambios

Todos los cambios importantes de este proyecto, por versión. La versión más reciente va arriba.

## [v1.0] — Sprint 2 (11 – 23 nov 2026; trabajo hecho el 28 nov)

### Agregado
- **R3 — Límite de reprogramaciones de un paquete** ([#6](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/6)): `reglas.puede_reprogramar_paquete()` permite reprogramar un paquete (de 10 o de 5) como máximo 3 veces; lanza `ValueError` con números negativos o que no son enteros. Escenarios en `features/reprogramacion_paquete.feature` y pruebas de aceptación.
- **Paquete de 5 sesiones a $1 450** ([#24](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/24)): nuevo parámetro `paquetes5` en `total_compra()`.
- **Requisito no funcional de robustez en la DoD** ([#22](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/22)): `tests/rnf/test_entradas_invalidas_s2.py` comprueba que toda entrada inválida se rechaza con mensaje y la app sigue funcionando.
- Burndown del Sprint 2 (`burndown_sprint2.xlsx`), métricas del Sprint 2 (`metricas/tablero_s2.tsv`, `metricas/consultas_s2.sql`) y documentos 09 a 14.

### Cambiado
- **Aviso del cliente (R1):** las sesiones grupales ahora son de **2 a 6 personas** (antes, de 2 a 4) ([#24](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/24)).
- `features/total_compra.feature` y su prueba de aceptación: nueva columna `paquetes5` y valores límite 5, 6 y 7 personas.
- `tests/rnf/test_robustez.py`: la entrada inválida de 5 personas pasó a 7, porque 5 ya es válida.
- `metricas/cargar_tablero.py`: versión 2, carga dos fotografías del tablero.

### Corregido
- Regresión provocada por el cambio del cliente: `total_compra()` rechazaba grupos de 5 y 6 personas y no conocía el paquete de 5 (ROJO `3773704` → VERDE `b304504`).

## [v0.1] — Sprint 1 (27 oct – 9 nov 2026)

### Agregado
- **R1 — Total de la compra** ([#3](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/3)): `reglas.total_compra()` (suelta $320, grupal $190 por persona de 2 a 4, paquete de 10 $2 700) con TDD, escenarios BDD y pruebas de aceptación.
- **R2 — Cambio o cancelación de una sesión** ([#1](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/1)): `reglas.cambio_de_sesion()` (24 h o más sin costo, de 4 a 24 h $80, menos de 4 h se pierde) con TDD, escenarios BDD y pruebas de aceptación.
- Prueba de robustez de entradas inválidas (`tests/rnf/test_robustez.py`) y regresión de la compra combinada.
- Product backlog, tablero kanban con límites WIP, refinamiento, requisitos no funcionales y métricas del Sprint 1 (documentos 01 a 08).
