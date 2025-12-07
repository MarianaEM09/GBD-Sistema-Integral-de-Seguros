CREATE SEQUENCE dbo.seq_clientes
    AS INT
    START WITH 0
    INCREMENT BY 1
    MINVALUE 0
    MAXVALUE 99999
    CYCLE;
GO

CREATE TRIGGER  trg_insertar_clientes
ON [dbo].[Clientes]
INSTEAD OF INSERT --“No insertes todavía. Primero haz lo que yo diga en este trigger, y luego inserta el registro como yo lo defina.”
AS
BEGIN
    INSERT INTO [dbo].[Clientes] (
        cliente_id, nombre_completo, email, telefono, direccion,
        pais, tipo_documento, numero_documento, fecha_registro
    )
    SELECT 
        NEXT VALUE FOR dbo.seq_clientes,
        nombre_completo,
        email,
        telefono,
        direccion,
        pais,
        tipo_documento,
        numero_documento,
        ISNULL(fecha_registro, GETDATE())
    FROM inserted;
END;
GO

CREATE SEQUENCE dbo.seq_polizas_MX
    AS INT
    START WITH 100000
    INCREMENT BY 1
    MINVALUE 100000
    MAXVALUE 199999
    CYCLE;
GO

CREATE SEQUENCE dbo.seq_polizas_US
    AS INT
    START WITH 200000
    INCREMENT BY 1
    MINVALUE 200000
    MAXVALUE 299999
    CYCLE;
GO

CREATE TRIGGER trg_insertar_polizas_regional
ON [dbo].[Polizas]
INSTEAD OF INSERT
AS
BEGIN
    INSERT INTO [dbo].[Polizas] (poliza_id, cliente_id, tipo_poliza, cobertura, prima_anual, fecha_inicio, fecha_fin, estado_poliza, region)
    SELECT 
        NEXT VALUE FOR dbo.seq_polizas_MX,  
        cliente_id,
        tipo_poliza,
        cobertura,
        prima_anual,
        fecha_inicio,
        fecha_fin,
        estado_poliza,
        region
    FROM inserted
    WHERE region IN ('México','Mexico');
    INSERT INTO [dbo].[Polizas] (poliza_id, cliente_id, tipo_poliza, cobertura, prima_anual, fecha_inicio, fecha_fin, estado_poliza, region)
    SELECT 
        NEXT VALUE FOR dbo.seq_polizas_US, 
        cliente_id,
        tipo_poliza,
        cobertura,
        prima_anual,
        fecha_inicio,
        fecha_fin,
        estado_poliza,
        region
    FROM inserted
    WHERE region IN ('Estados Unidos','EEUU');
END;
GO
CREATE SEQUENCE dbo.seq_siniestros
    AS INT
    START WITH 3000000     
    INCREMENT BY 1
    MINVALUE 3000000
    MAXVALUE 3999999
    CYCLE;
GO
CREATE SEQUENCE dbo.seq_pagos
    AS INT
    START WITH 4000000     
    INCREMENT BY 1
    MINVALUE 4000000
    MAXVALUE 4999999
    CYCLE;
GO
CREATE SEQUENCE dbo.seq_agentes_MX
    AS INT
    START WITH 5000000
    INCREMENT BY 1
    MINVALUE 5000000
    MAXVALUE 5999999
    CYCLE;
GO
CREATE SEQUENCE dbo.seq_agentes_US
    AS INT
    START WITH 6000000
    INCREMENT BY 1
    MINVALUE 6000000
    MAXVALUE 6999999
    CYCLE;
GO

CREATE TRIGGER trg_insertar_agentes_regional
ON [dbo].[Agentes]
INSTEAD OF INSERT
AS
BEGIN
    -- Agentes de México
    INSERT INTO [dbo].[Agentes] (
        agente_id, nombre_completo, region, puesto, usuario, contrasena, fecha_ingreso, estado
    )
    SELECT 
        NEXT VALUE FOR dbo.seq_agentes_MX,
        nombre_completo,
        region,
        puesto,
        usuario,
        contrasena,
        fecha_ingreso,
        estado
    FROM inserted
    WHERE region IN ('México', 'Mexico');

    INSERT INTO [dbo].[Agentes] (
        agente_id, nombre_completo, region, puesto, usuario, contrasena, fecha_ingreso, estado
    )
    SELECT 
        NEXT VALUE FOR dbo.seq_agentes_US,
        nombre_completo,
        region,
        puesto,
        usuario,
        contrasena,
        fecha_ingreso,
        estado
    FROM inserted
    WHERE region IN ('Estados Unidos','EEUU');
END;
GO
CREATE SEQUENCE dbo.seq_auditorias
    AS INT
    START WITH 7000000
    INCREMENT BY 1
    MINVALUE 7000000
    MAXVALUE 7999999
    CYCLE;
GO
CREATE TRIGGER trg_insertar_auditorias
ON [dbo].[Auditorias]
INSTEAD OF INSERT
AS
BEGIN
    INSERT INTO [dbo].[Auditorias] (
        auditoria_id, tabla_afectada, accion, usuario, fecha_cambio, detalles_cambio
    )
    SELECT 
        NEXT VALUE FOR dbo.seq_auditorias, 
        tabla_afectada,
        accion,
        usuario,
        fecha_cambio,
        detalles_cambio
    FROM inserted;
END;
GO





