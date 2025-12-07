--PIVOT SINIESTROS POR MES Y PAIS
SELECT *
FROM (
    SELECT 
        P.region,
        FORMAT(S.fecha_reporte, 'MMMM', 'es-ES') AS Mes,--tomar nombre en español
        COUNT(*) AS total_siniestros
    FROM dbo.Siniestros S
    INNER JOIN dbo.Polizas P
        ON S.poliza_id = P.poliza_id
    GROUP BY 
        P.region,
        FORMAT(S.fecha_reporte, 'MMMM', 'es-ES')
) AS Fuente
PIVOT (
    SUM(total_siniestros) 
    FOR Mes IN ([enero],[febrero],[marzo],[abril],[mayo],[junio],
                [julio],[agosto],[septiembre],[octubre],[noviembre],[diciembre])
) AS PivotSiniestros;


--CASE
SELECT
    poliza_id,
    cliente_id,
    tipo_poliza,
    prima_anual,
    estado_poliza,
    region,

    CASE
        WHEN tipo_poliza LIKE 'Auto%' AND prima_anual >= 12000 AND estado_poliza = 'Activa'
            THEN 'Riesgo Medio'
        WHEN tipo_poliza LIKE 'Auto%' AND prima_anual >= 12000 AND estado_poliza IN ('Cancelada','Suspendida')
            THEN 'Riesgo Alto'
        WHEN tipo_poliza LIKE 'Vida%' AND prima_anual < 6000 AND estado_poliza = 'Activa'
            THEN 'Riesgo Bajo'
        WHEN tipo_poliza LIKE 'Vida%' AND prima_anual >= 6000
            THEN 'Riesgo Medio'
        WHEN tipo_poliza LIKE 'Vida%' AND estado_poliza IN ('Cancelada','Suspendida')
            THEN 'Riesgo Alto'
        WHEN tipo_poliza = 'Hogar' AND prima_anual < 9000 AND region = 'Estados Unidos'
            THEN 'Riesgo Medio'
        WHEN tipo_poliza = 'Hogar' AND prima_anual < 9000 AND region = 'México'
            THEN 'Riesgo Bajo'
        ELSE 'No clasificada'
    END AS clasificacion
FROM dbo.Polizas;

--Polizas activas con siniestros pendientes
SELECT *
FROM Polizas p
WHERE p.estado_poliza = 'Activa'
  AND p.poliza_id IN (
        SELECT poliza_id
        FROM Siniestros
        WHERE estado_siniestro = 'Pendiente'
    );


--JOINS ENTRE TABLAS(REPORTE)
SELECT s.siniestro_id,s.fecha_reporte,s.tipo_siniestro,s.monto_estimado,s.estado_siniestro,s.descripcion AS descripcion_siniestro, p.poliza_id,
p.tipo_poliza,p.cobertura,p.prima_anual,p.fecha_inicio,p.fecha_fin,p.estado_poliza,p.region AS region_poliza,c.cliente_id,c.nombre_completo AS cliente_nombre,
c.email AS cliente_email,c.telefono AS cliente_telefono,c.pais AS cliente_pais,a.agente_id,a.nombre_completo AS agente_nombre,a.region AS agente_region,
a.usuario AS agente_usuario
FROM dbo.Siniestros s
LEFT JOIN dbo.Polizas p ON s.poliza_id = p.poliza_id
LEFT JOIN dbo.Clientes c ON p.cliente_id = c.cliente_id
LEFT JOIN dbo.Agentes a ON s.agente_id = a.agente_id;

--RANKING: Top 5 países con mayor volumen de siniestros reportados.
SELECT TOP 5
    c.pais,
    COUNT(s.siniestro_id) AS cantidad_siniestros
FROM dbo.Siniestros s
INNER JOIN dbo.Polizas p ON s.poliza_id = p.poliza_id
INNER JOIN dbo.Clientes c ON p.cliente_id = c.cliente_id
GROUP BY c.pais
ORDER BY cantidad_siniestros DESC;