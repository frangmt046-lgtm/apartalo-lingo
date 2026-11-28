# 11. TDD del Sprint 2
> Evidencia 2 · Ejercicio 3 · Temas 8 y 9 · 🎩 desarrollador

Commits en orden: [historial de `main`](https://github.com/frangmt046-lgtm/apartalo-lingo/commits/main)

## 11.1 Una regresión de verdad

**Commit ROJO** (pruebas con la regla nueva): [3773704 — ROJO: pruebas con la regla nueva de paquete de 5 y grupales de 2 a 6](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/3773704)
**Commit VERDE** (código corregido): [b304504 — VERDE: paquete de 5 sesiones y grupales de 2 a 6 personas](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/b304504)

En el commit ROJO solo cambié el `parametrize` de `tests/aceptacion/test_aceptacion_total_compra.py` (y la fila de 5 personas de `tests/rnf/test_robustez.py`, que ahora es una entrada válida y la cambié a 7). No toqué `reglas.py`.

Salida de pytest en ROJO:

```text
collecting ... collected 32 items
tests/aceptacion/test_aceptacion_cambio_sesion.py::test_cambio_de_sesion_segun_anticipacion[24-reprograma-0] PASSED [  3%]
tests/aceptacion/test_aceptacion_cambio_sesion.py::test_cambio_de_sesion_segun_anticipacion[23-reprograma-80] PASSED [  6%]
tests/aceptacion/test_aceptacion_cambio_sesion.py::test_cambio_de_sesion_segun_anticipacion[4-reprograma-80] PASSED [  9%]
tests/aceptacion/test_aceptacion_cambio_sesion.py::test_cambio_de_sesion_segun_anticipacion[3-pierde-0] PASSED [ 12%]
tests/aceptacion/test_aceptacion_total_compra.py::test_total_de_la_compra[1-0-0-0-0-320] FAILED [ 15%]
tests/aceptacion/test_aceptacion_total_compra.py::test_total_de_la_compra[0-1-2-0-0-380] FAILED [ 18%]
tests/aceptacion/test_aceptacion_total_compra.py::test_total_de_la_compra[0-1-4-0-0-760] FAILED [ 21%]
tests/aceptacion/test_aceptacion_total_compra.py::test_total_de_la_compra[0-1-5-0-0-950] FAILED [ 25%]
tests/aceptacion/test_aceptacion_total_compra.py::test_total_de_la_compra[0-1-6-0-0-1140] FAILED [ 28%]
tests/aceptacion/test_aceptacion_total_compra.py::test_total_de_la_compra[0-0-0-1-0-2700] FAILED [ 31%]
tests/aceptacion/test_aceptacion_total_compra.py::test_total_de_la_compra[0-0-0-0-1-1450] FAILED [ 34%]
tests/aceptacion/test_aceptacion_total_compra.py::test_total_de_la_compra[1-1-2-1-1-4850] FAILED [ 37%]
tests/aceptacion/test_aceptacion_total_compra.py::test_grupal_fuera_de_rango_se_rechaza[1] PASSED [ 40%]
tests/aceptacion/test_aceptacion_total_compra.py::test_grupal_fuera_de_rango_se_rechaza[7] PASSED [ 43%]
tests/rnf/test_robustez.py::test_horas_invalidas_se_rechazan[-1] PASSED  [ 46%]
...
tests/unitarias/test_total_compra.py::test_cantidades_negativas_dan_error PASSED [100%]

>       obtenido = total_compra(sueltas, grupales, personas, paquetes, paquetes5)
E       TypeError: total_compra() takes 4 positional arguments but 5 were given

========================= 8 failed, 24 passed in 0.10s =========================
```

- **¿Cuántas pruebas fallaron y cuáles?** 8 de 32: las 8 filas de `test_total_de_la_compra`. Todas con `TypeError`, porque la prueba ya manda el quinto dato (`paquetes5`) y la función solo recibía 4. Las 24 restantes (R2, las unitarias de R1, las `rnf` y el rechazo de 1 y 7 personas) siguieron en verde.
- **¿Acerté en mi predicción de la tabla FIT?** En parte. Acerté las 4 filas que marqué ❌ y la de 7 personas, pero **no** la de 4 personas ($760): la predije ✅ porque su valor esperado no cambió, y falló igual porque cambió la *forma* de llamar a la función. Aprendí que un cambio en la firma rompe también los casos que no cambiaron de valor. Ya actualicé la última columna en `09_cambio_del_cliente.md` (9.5).
- **¿El defecto estaba en la prueba o en el código?** En el **código**. La prueba dice lo que el cliente pide *ahora* (lo acordó el PO en #24); el código todavía hacía lo que se pidió en el Sprint 1. Por eso se corrige el código y la prueba se queda.
- **¿Qué pasaría si "arreglara" la prueba sin hablar con el PO?** Pondría la prueba en verde regresándola a la regla vieja (de 2 a 4 personas, sin paquete de 5): la suite diría "todo bien" pero la app seguiría rechazando grupos de 5 y 6 y no vendería el paquete que pidió Sofía. Las pruebas de aceptación dejarían de representar al cliente y el defecto llegaría a producción.

## 11.2 R3 con TDD

Función: `reglas.puede_reprogramar_paquete(reprogramaciones_hechas)` → `True` / `False`

| Ciclo | Commit ROJO | Commit VERDE | Commit REFACTOR (si hubo) |
|---|---|---|---|
| 1. Sin reprogramaciones se permite | [ac7fc1c](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/ac7fc1c) | [323b509](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/323b509) | — |
| 2. Con 3 reprogramaciones ya no | [064dc4e](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/064dc4e) | [6984bcd](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/6984bcd) | — |
| 3. Negativos lanzan `ValueError` | [876e1a8](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/876e1a8) | [9041621](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/9041621) | — |
| 4. No enteros (1.5, "dos", None) lanzan `ValueError` | [56429f0](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/56429f0) | [d767888](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/d767888) | [a378f0d](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/a378f0d) |

Decisiones de PO sobre dudas de R3 (también están en los criterios de aceptación de #6):
1. **El límite es por paquete, no por sesión**: 3 reprogramaciones en total entre todas las sesiones del paquete.
2. **La 3.ª reprogramación sí se permite**: con 0, 1 o 2 hechas → se permite; con 3 o más → no.
3. **Aplica igual al paquete de 10 y al nuevo paquete de 5** (cambio del cliente #24).
4. **Una sesión perdida (aviso con menos de 4 h, R2) no cuenta como reprogramación**: se pierde, no se mueve.
5. **El cargo de cada reprogramación lo sigue decidiendo R2** ($0 o $80); R3 solo dice si se permite.

## 11.3 R3 de escenario a prueba

- `.feature`: [`features/reprogramacion_paquete.feature`](../features/reprogramacion_paquete.feature) — valores límite 2 (última permitida) y 3 (primera rechazada).
- Prueba de aceptación: [`tests/aceptacion/test_aceptacion_reprogramacion_paquete.py`](../tests/aceptacion/test_aceptacion_reprogramacion_paquete.py) — `parametrize` con las 4 filas y comentarios `# Dado`, `# Cuando`, `# Entonces`.

## 11.4 Un requisito no funcional más

- **Restricción:** [#22 RNF: Entradas inválidas](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/22) — *el 100 % de las entradas inválidas se rechaza con un mensaje de error, sin que la app se cierre.*
- **Por qué esta y no otra:** el cambio del cliente movió justo un límite de validación (de 4 a 6 personas) y R3 trae entradas nuevas; si no la meto a la DoD en este sprint, una entrada mal validada puede pasar sin que nadie lo note. La de desempeño (#21) necesita una API y datos reales que todavía no existen.
- **Prueba:** [`tests/rnf/test_entradas_invalidas_s2.py`](../tests/rnf/test_entradas_invalidas_s2.py) (marca `rnf`, 9 pruebas) + la ya existente `tests/rnf/test_robustez.py`.
- **Cómo quedó mi DoD:**
  1. Pasar las pruebas pytest (todas las suites en verde).
  2. Cumple con los criterios de aceptación de la historia.
  3. Pasa las pruebas unitarias.
  4. El código se encuentra en `main`.
  5. *(Sprint 1, #23)* Cada regla de negocio tiene al menos 3 ciclos ROJO → VERDE visibles en el historial.
  6. ***(Sprint 2, #22)* Toda entrada inválida de la historia tiene una prueba `rnf` que comprueba que se rechaza con `ValueError` y mensaje.**

## 11.5 Cobertura de R3

- **Caminos** (cada `return` y cada `raise`): después del refactor, la función tiene 1 `raise` y 1 `return` cuyo resultado puede ser `True` o `False` → **3 caminos**: `raise` (no entero o negativo), `return True` (0 a 2) y `return False` (3 o más).
- **Caminos que recorren mis pruebas:**
  - `raise`: `test_reprogramaciones_negativas_lanzan_error`, `test_reprogramaciones_que_no_son_entero_lanzan_error` (1.5, "dos", None) y las `rnf` (−3, 2.5, "tres", True).
  - `return True`: `test_paquete_sin_reprogramaciones_se_puede_reprogramar` y las filas 0 y 2 de la aceptación.
  - `return False`: `test_paquete_con_3_reprogramaciones_ya_no_se_reprograma` y las filas 3 y 4 de la aceptación.
- **Cobertura:** 3 de 3 caminos = **100 %**.
- **Resultado final de `pytest`:** **55 passed** (21 unitarias, 18 de aceptación, 15 `rnf` y 1 de humo).

```text
$ pytest -q
.......................................................                  [100%]
55 passed in 0.06s
```
