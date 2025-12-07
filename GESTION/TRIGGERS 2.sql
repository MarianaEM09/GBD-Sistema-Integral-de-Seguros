--Validación de vigencia de la póliza antes de aceptar un siniestro o pago.
CREATE TRIGGER trg_ValidarVigenciaPoliza_Siniestros
ON Siniestros
AFTER INSERT
AS
BEGIN
    IF EXISTS (
        SELECT 1
        FROM INSERTED i
        INNER JOIN Polizas p ON i.poliza_id = p.poliza_id
        WHERE GETDATE() NOT BETWEEN p.fecha_inicio AND p.fecha_fin
    )
    BEGIN
        PRINT('La póliza no está vigente. Registro cancelado.');
        ROLLBACK TRANSACTION; 
        RETURN;
    END
END;
GO
CREATE TRIGGER trg_ValidarVigenciaPoliza_Pagos
ON Pagos
AFTER INSERT
AS
BEGIN
    IF EXISTS (
        SELECT 1
        FROM INSERTED i
        INNER JOIN Polizas p ON i.poliza_id = p.poliza_id
        WHERE GETDATE() NOT BETWEEN p.fecha_inicio AND p.fecha_fin
    )
    BEGIN
        PRINT('La póliza no está vigente. Pago cancelado.');
        ROLLBACK TRANSACTION;
        RETURN;
    END
END;
GO
--Actualización automática del estado de póliza al registrar pagos o siniestros.
CREATE TRIGGER trg_Pagos_Unico
ON dbo.Pagos
INSTEAD OF INSERT
AS
BEGIN
    -- 1) Verificar si alguna póliza está CANCELADA
    IF EXISTS (
        SELECT 1
        FROM Polizas p
        INNER JOIN inserted i ON p.poliza_id = i.poliza_id
        WHERE p.estado_poliza = 'Cancelada'
    )
    BEGIN
        PRINT ('La póliza está Cancelada y no se permite registrar pagos.');
        ROLLBACK TRANSACTION;
        RETURN;
    END;

    -- 2) Si no está cancelada, insertar el pago con el ID generado por la secuencia
    INSERT INTO dbo.Pagos (
        pago_id, poliza_id, fecha_pago, monto, metodo_pago, estado_pago
    )
    SELECT 
        NEXT VALUE FOR dbo.seq_pagos,
        poliza_id,
        fecha_pago,
        monto,
        metodo_pago,
        estado_pago
    FROM inserted;

    -- 3) Activar la póliza automáticamente si no está cancelada
    UPDATE p
    SET estado_poliza = 'Activa'
    FROM Polizas p
    INNER JOIN inserted i ON p.poliza_id = i.poliza_id
    WHERE p.estado_poliza <> 'Cancelada';
END;
GO
