# language: es
# Sprint 2: el cliente pidió un paquete de 5 sesiones ($1 450) y grupales de 2 a 6 personas (historia #24, cambia a #3).
Característica: total de una compra en Lingo

  Esquema del escenario: Calcular el total de una compra
    Dado que un alumno compra <sueltas> sesiones sueltas, <grupales> sesiones grupales de <personas> personas, <paquetes> paquetes de 10 y <paquetes5> paquetes de 5
    Cuando paga su compra
    Entonces el total es de <total> pesos

    Ejemplos:
      | sueltas | grupales | personas | paquetes | paquetes5 | total |
      | 1       | 0        | 0        | 0        | 0         | 320   |
      | 0       | 1        | 2        | 0        | 0         | 380   |
      | 0       | 1        | 4        | 0        | 0         | 760   |
      | 0       | 1        | 5        | 0        | 0         | 950   |
      | 0       | 1        | 6        | 0        | 0         | 1140  |
      | 0       | 0        | 0        | 1        | 0         | 2700  |
      | 0       | 0        | 0        | 0        | 1         | 1450  |
      | 1       | 1        | 2        | 1        | 1         | 4850  |

  Esquema del escenario: Rechazar una sesión grupal fuera del rango de personas
    Dado que un alumno compra 1 sesión grupal de <personas> personas
    Cuando paga su compra
    Entonces la app rechaza la compra con un error

    Ejemplos:
      | personas |
      | 1        |
      | 7        |
