--REGISTRAR SINIESTRO GENERAL 
CREATE PROCEDURE RegistrarSiniestroGeneral
AS
BEGIN
BEGIN TRY
    BEGIN TRANSACTION;

    DECLARE @poliza_id UNIQUEIDENTIFIER;
    SELECT TOP 1 @poliza_id = poliza_id
    FROM Polizas
    WHERE estado_poliza = 'Activa'
    ORDER BY fecha_inicio;

    IF @poliza_id IS NULL
    BEGIN
        THROW 50001, 'No hay pólizas activas disponibles.', 1;
    END

    DECLARE @agente_id UNIQUEIDENTIFIER;
    SELECT TOP 1 @agente_id = agente_id FROM Agentes ORDER BY agente_id;

    IF @agente_id IS NULL
    BEGIN
        THROW 50002, 'No existen agentes registrados.', 1;
    END

    INSERT INTO Siniestros (siniestro_id, poliza_id, fecha_reporte, tipo_siniestro, monto_estimado, descripcion, agente_id)
    VALUES (NEWID(), @poliza_id, GETDATE(), 'General', 10000, 'Siniestro generado automáticamente.', @agente_id);

    UPDATE Polizas
    SET estado_poliza = 'En siniestro'
    WHERE poliza_id = @poliza_id;

    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    ROLLBACK TRANSACTION;
    THROW;
END CATCH
END;

--CANCELAR POLIZA CON REVERSION
CREATE PROCEDURE CancelarPolizaconReversion
AS
BEGIN
BEGIN TRY
    BEGIN TRANSACTION;

    DECLARE @poliza_id UNIQUEIDENTIFIER;
    SELECT TOP 1 @poliza_id = poliza_id
    FROM Polizas
    WHERE estado_poliza = 'Activa'
    ORDER BY fecha_inicio;

    IF @poliza_id IS NULL
    BEGIN
        THROW 50003, 'No existen pólizas activas para cancelar.', 1;
    END

    IF NOT EXISTS (SELECT 1 FROM Pagos WHERE poliza_id = @poliza_id AND estado_pago = 'Pendiente')
    BEGIN
        PRINT 'La póliza no tiene pagos pendientes. Se cancela directamente.';
    END

    UPDATE Pagos
    SET estado_pago = 'Revertido'
    WHERE poliza_id = @poliza_id AND estado_pago = 'Pendiente';

    UPDATE Polizas
    SET estado_poliza = 'Cancelada'
    WHERE poliza_id = @poliza_id;

    COMMIT TRANSACTION;
    PRINT 'Póliza cancelada y pagos pendientes revertidos correctamente.';
END TRY
BEGIN CATCH
    ROLLBACK TRANSACTION;
    THROW;
END CATCH
END;

--INTEGRIDAD DE REGIONES
CREATE PROCEDURE IntegridadDeRegiones
AS
BEGIN
BEGIN TRY
    BEGIN TRANSACTION;

    DECLARE @poliza_id UNIQUEIDENTIFIER, @region VARCHAR(50);
    SELECT TOP 1 @poliza_id = poliza_id, @region = region
    FROM Polizas
    WHERE estado_poliza = 'Activa'
    ORDER BY fecha_inicio;

    IF @poliza_id IS NULL
    BEGIN
        THROW 50004, 'No existen pólizas activas para actualizar.', 1;
    END

    UPDATE Polizas
    SET estado_poliza = 'Verificada'
    WHERE poliza_id = @poliza_id;

    INSERT INTO Auditorias (auditoria_id, tabla_afectada, accion, usuario, detalles_cambio)
    VALUES (NEWID(), 'Polizas', 'Actualizacion Regional', SYSTEM_USER, CONCAT('La póliza ', @poliza_id, ' fue actualizada en la región ', @region));

    COMMIT TRANSACTION;
    PRINT 'Integridad garantizada entre regiones.';
END TRY
BEGIN CATCH
    ROLLBACK TRANSACTION;
    THROW;
END CATCH
END;

--PROCESAR ACTUALIZACION POLIZA 
CREATE PROCEDURE ProcesarActualizacionPoliza
AS
BEGIN
BEGIN TRY
    BEGIN TRANSACTION;

    UPDATE Polizas
    SET tipo_poliza = tipo_poliza
    WHERE poliza_id = '00000000-0000-0000-0000-000000000010'; -- ejemplo con GUID

    INSERT INTO Siniestros (siniestro_id, poliza_id, fecha_reporte, tipo_siniestro)
    VALUES (NEWID(), '00000000-0000-0000-0000-000000000010', GETDATE(), 'General');

    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK;

    INSERT INTO AuditoriaErrores (fecha_error, procedimiento, mensaje_error)
    VALUES (GETDATE(), 'ProcesarActualizacionPoliza', ERROR_MESSAGE());

    THROW;
END CATCH
END;

