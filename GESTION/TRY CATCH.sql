--SINIESTROS CON TRY CATCH
	CREATE PROCEDURE sp_InsertarSiniestroSeguro
    @poliza_id INT,
    @tipo_siniestro VARCHAR(50),
    @monto_estimado DECIMAL(10,2),
    @descripcion VARCHAR(200),
    @agente_id INT
AS
BEGIN
    BEGIN TRY
        BEGIN TRAN;
        IF EXISTS (
            SELECT 1
            FROM Polizas
            WHERE poliza_id = @poliza_id
              AND estado_poliza IN ('Cancelada','Suspendida')
        )
        BEGIN
            THROW 51111, 'La póliza no está activa. No se puede registrar el siniestro.', 1;
        END;

        INSERT INTO Siniestros (poliza_id, fecha_reporte, tipo_siniestro,monto_estimado, estado_siniestro, descripcion, agente_id)
        VALUES (@poliza_id, GETDATE(), @tipo_siniestro,@monto_estimado, 'Pendiente', @descripcion, @agente_id);
        COMMIT TRAN;
        PRINT 'Siniestro registrado correctamente.';
    END TRY
    BEGIN CATCH
	IF XACT_STATE() <> 0
            ROLLBACK TRAN;
        INSERT INTO AuditoriaFallos (procedimiento, error_numero, error_mensaje)
        VALUES('sp_InsertarSiniestroSeguro', ERROR_NUMBER(), ERROR_MESSAGE());
        PRINT 'Error al registrar el siniestro. Revisar AuditoriaFallos.';
    END CATCH
END;
GO 
-- CLIENTES CON TRY CATCH
CREATE OR ALTER PROCEDURE sp_InsertarClienteSeguro
    @nombre_completo VARCHAR(100),
    @email VARCHAR(100),
    @telefono VARCHAR(20),
    @direccion VARCHAR(150),
    @pais VARCHAR(50),
    @tipo_documento VARCHAR(20),
    @numero_documento VARCHAR(30)
AS
BEGIN
    BEGIN TRY
        BEGIN TRAN;
        IF EXISTS (
            SELECT 1
            FROM Clientes
            WHERE email = @email
        )
        BEGIN
            THROW 52000, 'El correo electrónico ya está registrado. No se puede insertar el cliente.', 1;
        END;
        INSERT INTO Clientes (nombre_completo, email, telefono, direccion,pais, tipo_documento, numero_documento, fecha_registro)
        VALUES (@nombre_completo, @email, @telefono, @direccion,@pais, @tipo_documento, @numero_documento, GETDATE());
        COMMIT TRAN;
        PRINT 'Cliente registrado correctamente.';
    END TRY
    BEGIN CATCH
    IF XACT_STATE() <> 0
        ROLLBACK TRAN;

    -- Inserción fuera de la transacción
    BEGIN TRAN;
    INSERT INTO AuditoriaFallos (procedimiento, error_numero, error_mensaje)
    VALUES('sp_InsertarSiniestroSeguro', ERROR_NUMBER(), ERROR_MESSAGE());
    COMMIT TRAN;

    PRINT 'Error al registrar el siniestro. Revisar AuditoriaFallos.';
END CATCH
END;
GO