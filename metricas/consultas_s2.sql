-- Evidencia 2 · Ejercicio 6 · Sprint 1 contra Sprint 2.
-- Tablas: `tablero` (fotografía del Sprint 1) y `tablero_s2` (fotografía del Sprint 2).
-- Para ver sus columnas corre primero:
--     python metricas/cargar_tablero.py metricas/tablero.tsv metricas/tablero_s2.tsv
-- Termina cada consulta con punto y coma (;). Las líneas que empiezan con -- son comentarios.

-- a) Puntos comprometidos y entregados de cada sprint, en una sola consulta
SELECT 'Sprint 1' AS sprint, SUM(puntos) AS comprometidos,
       SUM(CASE WHEN estado = 'Liberación' THEN puntos ELSE 0 END) AS entregados
FROM tablero WHERE sprint = 'Sprint 1'
UNION ALL
SELECT 'Sprint 2', SUM(puntos),
       SUM(CASE WHEN estado = 'Liberación' THEN puntos ELSE 0 END)
FROM tablero_s2 WHERE sprint = 'Sprint 2';

-- b) Velocidad del periodo de cada sprint y del periodo completo (entregados ÷ comprometidos)
WITH s AS (
  SELECT 'Sprint 1' AS sprint, SUM(puntos) AS comp, SUM(CASE WHEN estado = 'Liberación' THEN puntos ELSE 0 END) AS entr
  FROM tablero WHERE sprint = 'Sprint 1'
  UNION ALL
  SELECT 'Sprint 2', SUM(puntos), SUM(CASE WHEN estado = 'Liberación' THEN puntos ELSE 0 END)
  FROM tablero_s2 WHERE sprint = 'Sprint 2'
)
SELECT sprint, ROUND(1.0 * entr / comp, 2) AS velocidad_periodo FROM s
UNION ALL
SELECT 'Periodo completo', ROUND(1.0 * SUM(entr) / SUM(comp), 2) FROM s;

-- c) Tiempo de ciclo promedio (días de inicio a terminado) de cada sprint
SELECT 'Sprint 1' AS sprint, AVG(julianday(terminado) - julianday(inicio)) AS tiempo_ciclo_dias
FROM tablero WHERE sprint = 'Sprint 1' AND estado = 'Liberación'
UNION ALL
SELECT 'Sprint 2', AVG(julianday(terminado) - julianday(inicio))
FROM tablero_s2 WHERE sprint = 'Sprint 2' AND estado = 'Liberación';

-- d) Historias que pasaron del Sprint 1 al Sprint 2
SELECT s1.titulo, s1.puntos, s1.estado AS estado_s1, s2.estado AS estado_s2
FROM tablero AS s1 JOIN tablero_s2 AS s2 ON s1.titulo = s2.titulo
WHERE s1.sprint = 'Sprint 1' AND s2.sprint = 'Sprint 2';

-- d') Comprobación: cuántas historias pasaron (si sale 0, la consulta d no regresa filas)
SELECT COUNT(*) AS historias_que_pasaron
FROM tablero AS s1 JOIN tablero_s2 AS s2 ON s1.titulo = s2.titulo
WHERE s1.sprint = 'Sprint 1' AND s2.sprint = 'Sprint 2';

-- e) Puntos que quedan sin liberar en el backlog y sprints que faltan con tu velocidad del Sprint 2
--    (sin la épica Won't; se redondea hacia arriba)
WITH quedan AS (
  SELECT SUM(puntos) AS puntos FROM tablero_s2
  WHERE estado <> 'Liberación' AND puntos IS NOT NULL AND prioridad <> 'Won''t'
), vel AS (
  SELECT SUM(puntos) AS v FROM tablero_s2 WHERE sprint = 'Sprint 2' AND estado = 'Liberación'
)
SELECT quedan.puntos AS puntos_que_quedan, vel.v AS velocidad_s2,
       ROUND(1.0 * quedan.puntos / vel.v, 2) AS sprints_exactos,
       CAST((quedan.puntos + vel.v - 1) / vel.v AS INTEGER) AS sprints_que_faltan
FROM quedan, vel;
