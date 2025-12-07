--INDICES 
-- Índice único en email (ya existe)
CREATE UNIQUE INDEX idx_clientes_email
ON Clientes(email);

-- Índice único en numero_documento
CREATE UNIQUE INDEX idx_clientes_numero_documento
ON Clientes(numero_documento);

-- Índices compuestos en (tipo_poliza, region)
CREATE INDEX idx_polizas_tipo_region
ON Polizas(tipo_poliza, region);

--Índices en estado_siniestro y fecha_reporte
-- Índice para estado del siniestro
CREATE INDEX idx_siniestros_estado
ON Siniestros(estado_siniestro);

-- Índice para fecha de reporte
CREATE INDEX idx_siniestros_fecha
ON Siniestros(fecha_reporte);