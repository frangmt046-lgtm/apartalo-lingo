# 9. El cliente cambió de opinión
> Evidencia 2 · Ejercicio 1 · Temas 5, 6 y 7 · 🎩 PO (y 🎩 desarrollador en 9.5)

**El aviso de mi cliente (cópialo tal cual):**

> Sofía: *"Muchos no pueden pagar el paquete de 10. Y los grupos de 4 se nos quedan chicos."*
>
> Regla nueva: nuevo **paquete de 5 sesiones individuales: $1 450**. Las sesiones grupales ahora son de **2 a 6 personas** (antes, de 2 a 4).

**Regla que cambia:** R1 (total de la compra)

## 9.1 La historia del cambio

- Issue nuevo: [#24 HU: Paquete de 5 sesiones y grupales de 2 a 6 personas](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/24)
- Historia original: [#3 HU: Pagar total](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/3) (no se borra: queda como registro de lo que se pidió en el Sprint 1). También toca a [#9](https://github.com/frangmt046-lgtm/apartalo-lingo/issues/9), que decía "2 a 4 personas".

> Como **alumno**, quiero **comprar un paquete de 5 sesiones o una sesión grupal de hasta 6 personas**, para **pagar menos sin comprometerme con 10 sesiones y poder estudiar con más compañeros**.

Criterios de aceptación de #24:
1. Si compro un paquete de 5 sesiones el costo es de **$1 450**.
2. Una sesión grupal acepta de **2 a 6** personas a $190 por persona; con 1 o con 7 o más, la app rechaza la compra.
3. El paquete de 10 ($2 700), la sesión suelta ($320) y la compra combinada siguen funcionando igual.

## 9.2 Análisis de impacto

| Elemento (historia, `.feature`, prueba, función, documento) | ¿Cambia, se queda igual o hay que revisarlo? | Por qué |
|---|---|---|
| Historia #3 Pagar total | Se queda igual | Es el registro de lo que se pidió antes; el cambio vive en #24, enlazada a #3 |
| Historia #9 Reservar una sesión grupal | Hay que revisarlo | Su criterio dice "menos de 2 o más de 4"; debe decir 2 a 6 |
| Historia #8 Comprar un paquete de 10 | Se queda igual | El paquete de 10 no cambia de precio |
| Historia #7 Ver cuántas sesiones me quedan | Hay que revisarlo | El contador "4/10" ahora también puede ser "2/5" |
| Historia #6 Limitar reprogramaciones (R3) | Hay que revisarlo | ¿El paquete de 5 también tiene 3 reprogramaciones? (decidido en 11.2: sí) |
| `features/total_compra.feature` | Cambia | Nueva columna `paquetes5` y valores límite 5, 6 y 7 personas |
| `features/cambio_sesion.feature` (R2) | Se queda igual | R2 no cambia |
| `tests/aceptacion/test_aceptacion_total_compra.py` | Cambia | Su `parametrize` debe decir lo que pide ahora el cliente |
| `tests/unitarias/test_total_compra.py` | Hay que revisarlo | Siguen pasando; se agregan pruebas del paquete de 5 y de 6/7 personas |
| `tests/rnf/test_robustez.py` | Cambia | Usaba 5 personas como entrada inválida; ahora 5 es válida → se cambia a 7 |
| `reglas.total_compra()` | Cambia | Nuevo parámetro `paquetes5` y validación de 2 a 6 personas |
| `reglas.cambio_de_sesion()` (R2) | Se queda igual | No depende de R1 |
| RNF #22 Entradas inválidas | Hay que revisarlo | Su texto dice "personas fuera de 2 a 4" |
| `docs/02_backlog.md` (glosario "Paquete", "Sesión grupal") | Hay que revisarlo | Los términos del lenguaje ubicuo cambian de significado |
| Prototipo de Figma (pantalla de compra) | Hay que revisarlo | Falta el botón del paquete de 5 |

## 9.3 Refinamiento

- **Prioridad (MoSCoW):** Must — es lo que el cliente pidió y afecta cómo cobra hoy.
- **Puntos:** 3 (es un cambio pequeño a una función que ya existe y tiene pruebas).
- **¿Cabe en mi carga máxima actualizada?** Sí: 3 ≤ 7 (ver `10_sprint2_planeacion.md`, 10.2).
- **Si la dividí:** no fue necesario.

## 9.4 Escenarios actualizados

Archivo modificado: [`features/total_compra.feature`](../features/total_compra.feature)

Valores límite nuevos que agregué:
- **6 personas** (nuevo máximo válido) → $1 140
- **5 personas** (antes era inválido, ahora válido) → $950
- **7 personas** (primer valor inválido nuevo) → error
- **1 paquete de 5** → $1 450, y una compra combinada con paquete de 5 → $4 850

Cada escenario tiene una sola transición (Dado → Cuando → Entonces).

## 9.5 Tabla FIT: antes y después

> La predicción se escribió **antes de tocar el código** (commit [906b163](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/906b163)). La columna "Resultado real" se llenó en el Ejercicio 3 con la salida del commit ROJO [3773704](https://github.com/frangmt046-lgtm/apartalo-lingo/commit/3773704) (ver `11_tdd_sprint2.md`).

| sueltas, grupales, personas, paquetes 10 | paquetes 5 | Esperado antes del aviso | Esperado ahora | ¿Mi código actual pasaría? (predicción) | Resultado real |
|---|---|---|---|---|---|
| 0, 1, 4, 0 | 0 | $760 | $760 | ✅ | ❌ falló: `TypeError` — la prueba ahora manda 5 argumentos y la función solo aceptaba 4 (no lo predije) |
| 0, 1, 5, 0 | 0 | error (más de 4) | $950 | ❌ | ❌ falló: `ValueError` en lugar de 950 |
| 0, 1, 6, 0 | 0 | error (más de 4) | $1 140 | ❌ | ❌ falló: `ValueError` en lugar de 1140 |
| 0, 1, 7, 0 | 0 | error | error | ✅ | ✅ pasó (lanza `ValueError`, prueba aparte con 4 argumentos) |
| 0, 0, 0, 0 | 1 | no existía | $1 450 | ❌ | ❌ falló: `TypeError` (no existe el parámetro) |
| 1, 1, 2, 1 | 1 | no existía | $4 850 | ❌ | ❌ falló: `TypeError` |

## 9.6 Reflexión: ¿por qué en cascada sería caro?

En cascada, los requisitos se congelan al inicio y el cambio llegaría cuando el diseño, el código y las pruebas ya están "cerrados": habría que reabrir el documento de requisitos, rehacer el diseño y volver a probar todo al final. Aquí aplico el valor **"respuesta ante el cambio sobre seguir un plan"**: el cambio entra como una historia nueva (#24) al siguiente sprint, el análisis de impacto me dice exactamente qué tocar y las pruebas automáticas de R1 me avisan en segundos qué se rompió. El costo es una historia de 3 puntos, no un proyecto rehecho.
