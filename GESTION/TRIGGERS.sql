CREATE TABLE AuditoriaPolizasInsercion(
    id INT IDENTITY(1,1) PRIMARY KEY,
    poliza_id UNIQUEIDENTIFIER,
    cliente_id UNIQUEIDENTIFIER,
    nombre_completo VARCHAR(150),
    tipo_poliza VARCHAR(50),
    cobertura VARCHAR(100),
    prima_anual DECIMAL(10,2),
    fecha_inicio DATE,
    fecha_fin DATE,
    estado_poliza VARCHAR(20),
    region VARCHAR(50),
    fecha_registro DATETIME DEFAULT GETDATE()
);
GO

CREATE TABLE AuditoriaPolizasActualizacion (
    id INT IDENTITY(1,1) PRIMARY KEY,
    poliza_id UNIQUEIDENTIFIER,
    cliente_id_anterior UNIQUEIDENTIFIER,
    nombre_completo_anterior VARCHAR(150),
    tipo_poliza_anterior VARCHAR(50),
    cobertura_anterior VARCHAR(100),
    prima_anual_anterior DECIMAL(10,2),
    fecha_inicio_anterior DATE,
    fecha_fin_anterior DATE,
    estado_poliza_anterior VARCHAR(20),
    cliente_id_nuevo UNIQUEIDENTIFIER,
    nombre_completo_nuevo VARCHAR(150),
    tipo_poliza_nuevo VARCHAR(50),
    cobertura_nuevo VARCHAR(100),
    prima_anual_nuevo DECIMAL(10,2),
    fecha_inicio_nuevo DATE,
    fecha_fin_nuevo DATE,
    estado_poliza_nuevo VARCHAR(20),
    fecha_registro DATETIME DEFAULT GETDATE()
);
GO

CREATE TABLE AuditoriaPolizasEliminacion (
    id INT IDENTITY(1,1) PRIMARY KEY,
    poliza_id UNIQUEIDENTIFIER,
    cliente_id UNIQUEIDENTIFIER,
    nombre_completo VARCHAR(150),
    tipo_poliza VARCHAR(50),
    cobertura VARCHAR(100),
    prima_anual DECIMAL(10,2),
    fecha_inicio DATE,
    fecha_fin DATE,
    estado_poliza VARCHAR(20),
    fecha_registro DATETIME DEFAULT GETDATE()
);
GO
CREATE TRIGGER trg_Polizas_Insercion
ON Polizas
AFTER INSERT
AS
BEGIN
    INSERT INTO AuditoriaPolizasInsercion(poliza_id, cliente_id, nombre_completo, tipo_poliza, cobertura, prima_anual, fecha_inicio, fecha_fin, estado_poliza, region)
    SELECT poliza_id, cliente_id, nombre_completo, tipo_poliza, cobertura, prima_anual, fecha_inicio, fecha_fin, estado_poliza, region
    FROM inserted;
END
GO

CREATE TRIGGER trg_Polizas_Actualizacion
ON Polizas
AFTER UPDATE
AS
BEGIN
    INSERT INTO AuditoriaPolizasActualizacion 
    (poliza_id, cliente_id_anterior, nombre_completo_anterior, tipo_poliza_anterior, cobertura_anterior, prima_anual_anterior, fecha_inicio_anterior, fecha_fin_anterior, estado_poliza_anterior,
     cliente_id_nuevo, nombre_completo_nuevo, tipo_poliza_nuevo, cobertura_nuevo, prima_anual_nuevo, fecha_inicio_nuevo, fecha_fin_nuevo, estado_poliza_nuevo)
    SELECT d.poliza_id,
           d.cliente_id, d.nombre_completo, d.tipo_poliza, d.cobertura, d.prima_anual, d.fecha_inicio, d.fecha_fin, d.estado_poliza,
           i.cliente_id, i.nombre_completo, i.tipo_poliza, i.cobertura, i.prima_anual, i.fecha_inicio, i.fecha_fin, i.estado_poliza
    FROM deleted d
    INNER JOIN inserted i ON d.poliza_id = i.poliza_id;
END
GO

CREATE TRIGGER trg_Polizas_Eliminacion
ON Polizas
AFTER DELETE
AS
BEGIN
    INSERT INTO AuditoriaPolizasEliminacion(poliza_id, cliente_id, nombre_completo, tipo_poliza, cobertura, prima_anual, fecha_inicio, fecha_fin, estado_poliza)
    SELECT poliza_id, cliente_id, nombre_completo, tipo_poliza, cobertura, prima_anual, fecha_inicio, fecha_fin, estado_poliza
    FROM deleted;
END
GO


SELECT * FROM AuditoriaPolizasInsercion
SELECT * FROM AuditoriaPolizasEliminacion
SELECT * FROM AuditoriaPolizasActualizacion

---SINIESTROS-----------------
CREATE TABLE AuditoriaSiniestrosInsercion (
    id INT PRIMARY KEY IDENTITY(1,1),
    siniestro_id UNIQUEIDENTIFIER,
    poliza_id UNIQUEIDENTIFIER NOT NULL,
    fecha_reporte DATE,
    tipo_siniestro VARCHAR(50),
    monto_estimado DECIMAL(10,2),
    estado_siniestro VARCHAR(20),
    descripcion VARCHAR(200),
    agente_id UNIQUEIDENTIFIER,
    fecha_registro DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (poliza_id) REFERENCES dbo.Polizas(poliza_id),
    FOREIGN KEY (agente_id) REFERENCES dbo.Agentes(agente_id)
);
GO

CREATE TABLE AuditoriaSiniestrosActualizacion (
    id INT PRIMARY KEY IDENTITY(1,1),
    siniestro_id UNIQUEIDENTIFIER,
    poliza_id_anterior UNIQUEIDENTIFIER NOT NULL,
    fecha_reporte_anterior DATE,
    tipo_siniestro_anterior VARCHAR(50),
    monto_estimado_anterior DECIMAL(10,2),
    estado_siniestro_anterior VARCHAR(20),
    descripcion_anterior VARCHAR(200),
    agente_id_anterior UNIQUEIDENTIFIER,
    poliza_id_nuevo UNIQUEIDENTIFIER NOT NULL,
    fecha_reporte_nuevo DATE,
    tipo_siniestro_nuevo VARCHAR(50),
    monto_estimado_nuevo DECIMAL(10,2),
    estado_siniestro_nuevo VARCHAR(20),
    descripcion_nuevo VARCHAR(200),
    agente_id_nuevo UNIQUEIDENTIFIER,
    fecha_registro DATETIME DEFAULT GETDATE()
);
GO

CREATE TABLE AuditoriaSiniestrosEliminacion (
    id INT PRIMARY KEY IDENTITY(1,1),
    siniestro_id UNIQUEIDENTIFIER,
    poliza_id UNIQUEIDENTIFIER NOT NULL,
    fecha_reporte DATE,
    tipo_siniestro VARCHAR(50),
    monto_estimado DECIMAL(10,2),
    estado_siniestro VARCHAR(20),
    descripcion VARCHAR(200),
    agente_id UNIQUEIDENTIFIER,
    fecha_registro DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (poliza_id) REFERENCES dbo.Polizas(poliza_id),
    FOREIGN KEY (agente_id) REFERENCES dbo.Agentes(agente_id)
);
GO
CREATE TRIGGER trg_Siniestros_Insercion
ON Siniestros
AFTER INSERT
AS
BEGIN
    INSERT INTO AuditoriaSiniestrosInsercion(siniestro_id, poliza_id, fecha_reporte, tipo_siniestro, monto_estimado, estado_siniestro, descripcion, agente_id)
    SELECT siniestro_id, poliza_id, fecha_reporte, tipo_siniestro, monto_estimado, estado_siniestro, descripcion, agente_id
    FROM inserted;
END
GO

CREATE TRIGGER trg_Siniestros_Actualizacion
ON Siniestros
AFTER UPDATE
AS
BEGIN
    INSERT INTO AuditoriaSiniestrosActualizacion(
        siniestro_id,
        poliza_id_anterior, fecha_reporte_anterior, tipo_siniestro_anterior, monto_estimado_anterior, estado_siniestro_anterior, descripcion_anterior, agente_id_anterior,
        poliza_id_nuevo, fecha_reporte_nuevo, tipo_siniestro_nuevo, monto_estimado_nuevo, estado_siniestro_nuevo, descripcion_nuevo, agente_id_nuevo
    )
    SELECT 
        d.siniestro_id,
        d.poliza_id, d.fecha_reporte, d.tipo_siniestro, d.monto_estimado, d.estado_siniestro, d.descripcion, d.agente_id,
        i.poliza_id, i.fecha_reporte, i.tipo_siniestro, i.monto_estimado, i.estado_siniestro, i.descripcion, i.agente_id
    FROM deleted d
    INNER JOIN inserted i ON d.siniestro_id = i.siniestro_id;
END
GO

CREATE TRIGGER trg_Siniestros_Eliminacion
ON Siniestros
AFTER DELETE
AS
BEGIN
    INSERT INTO AuditoriaSiniestrosEliminacion(siniestro_id, poliza_id, fecha_reporte, tipo_siniestro, monto_estimado, estado_siniestro, descripcion, agente_id)
    SELECT siniestro_id, poliza_id, fecha_reporte, tipo_siniestro, monto_estimado, estado_siniestro, descripcion, agente_id
    FROM deleted;
END
GO

SELECT * FROM AuditoriaSiniestrosInsercion
SELECT * FROM AuditoriaSiniestrosEliminacion
SELECT * FROM AuditoriaSiniestrosActualizacion

---PAGOS
CREATE TABLE AuditoriaPagosInsercion (
    id INT IDENTITY(1,1) PRIMARY KEY,
    pago_id UNIQUEIDENTIFIER,
    poliza_id UNIQUEIDENTIFIER,
    monto DECIMAL(10,2),
    metodo_pago VARCHAR(30),
    estado_pago VARCHAR(20),
    fecha_pago DATE,
    fecha_registro DATETIME DEFAULT GETDATE()
);
GO

CREATE TABLE AuditoriaPagosActualizacion (
    id INT IDENTITY(1,1) PRIMARY KEY,
    pago_id UNIQUEIDENTIFIER,
    poliza_id_anterior UNIQUEIDENTIFIER,
    monto_anterior DECIMAL(10,2),
    metodo_pago_anterior VARCHAR(30),
    estado_pago_anterior VARCHAR(20),
    fecha_pago_anterior DATE,
    poliza_id_nuevo UNIQUEIDENTIFIER,
    monto_nuevo DECIMAL(10,2),
    metodo_pago_nuevo VARCHAR(30),
    estado_pago_nuevo VARCHAR(20),
    fecha_pago_nuevo DATE,
    fecha_registro DATETIME DEFAULT GETDATE()
);
GO

CREATE TABLE AuditoriaPagosEliminacion (
    id INT IDENTITY(1,1) PRIMARY KEY,
    pago_id UNIQUEIDENTIFIER,
    poliza_id UNIQUEIDENTIFIER,
    monto DECIMAL(10,2),
    metodo_pago VARCHAR(30),
    estado_pago VARCHAR(20),
    fecha_pago DATE,
    fecha_registro DATETIME DEFAULT GETDATE()
);
GO
CREATE TRIGGER trg_Pagos_Insercion
ON Pagos
AFTER INSERT
AS
BEGIN
    INSERT INTO AuditoriaPagosInsercion(pago_id, poliza_id, monto, metodo_pago, estado_pago, fecha_pago)
    SELECT pago_id, poliza_id, monto, metodo_pago, estado_pago, fecha_pago
    FROM inserted;
END
GO

CREATE TRIGGER trg_Pagos_Actualizacion
ON Pagos
AFTER UPDATE
AS
BEGIN
    INSERT INTO AuditoriaPagosActualizacion(
        pago_id, poliza_id_anterior, monto_anterior, metodo_pago_anterior, estado_pago_anterior, fecha_pago_anterior,
        poliza_id_nuevo, monto_nuevo, metodo_pago_nuevo, estado_pago_nuevo, fecha_pago_nuevo
    )
    SELECT 
        d.pago_id, d.poliza_id, d.monto, d.metodo_pago, d.estado_pago, d.fecha_pago,
        i.poliza_id, i.monto, i.metodo_pago, i.estado_pago, i.fecha_pago
    FROM deleted d
    INNER JOIN inserted i ON d.pago_id = i.pago_id;
END
GO

CREATE TRIGGER trg_Pagos_Eliminacion
ON Pagos
AFTER DELETE
AS
BEGIN
    INSERT INTO AuditoriaPagosEliminacion(pago_id, poliza_id, monto, metodo_pago, estado_pago, fecha_pago)
    SELECT pago_id, poliza_id, monto, metodo_pago, estado_pago, fecha_pago
    FROM deleted;
END
GO

SELECT * FROM AuditoriaPagosInsercion
SELECT * FROM AuditoriaPagosEliminacion
SELECT * FROM AuditoriaPagosActualizacion


