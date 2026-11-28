# language: es
# R3 (historia #6): un paquete se puede reprogramar como máximo 3 veces.
Característica: Límite de reprogramaciones de un paquete en Lingo

  Esquema del escenario: Decidir si un paquete se puede reprogramar otra vez
    Dado que un alumno ya reprogramó <hechas> veces sesiones de su paquete
    Cuando pide reprogramar otra sesión del paquete
    Entonces la app responde que <permitido> se puede reprogramar

    Ejemplos:
      | hechas | permitido |
      | 0      | sí        |
      | 2      | sí        |
      | 3      | no        |
      | 4      | no        |
