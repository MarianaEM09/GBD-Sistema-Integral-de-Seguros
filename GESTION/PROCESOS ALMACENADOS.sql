--REGISTRAR NUEVA POLIZA
CREATE PROCEDURE RegistrarNuevaPoliza
AS
BEGIN
BEGIN TRY
    BEGIN TRANSACTION;

    DECLARE @nuevoIDPoliza UNIQUEIDENTIFIER = NEWID();
    DECLARE @clienteSeleccionado UNIQUEIDENTIFIER;

    SELECT TOP 1 @clienteSeleccionado = cliente_id
    FROM Clientes
    ORDER BY NEWID();

    IF @clienteSeleccionado IS NULL
    BEGIN
        THROW 50001, 'No existen clientes registrados.', 1;
    END

    INSERT INTO Polizas (poliza_id, cliente_id, tipo_poliza, cobertura, prima_anual, fecha_inicio, fecha_fin, estado_poliza, region)
    VALUES (
        @nuevoIDPoliza,
        @clienteSeleccionado,
        'Auto',
        'Cobertura amplia',
        3500.00,
        GETDATE(),
        DATEADD(YEAR,1,GETDATE()),
        'Activa',
        'Nacional'
    );

    COMMIT;
    PRINT 'Póliza creada correctamente y vinculada al cliente.';
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK;

    INSERT INTO Auditorias (auditoria_id, tabla_afectada, accion, usuario, detalles_cambio)
    VALUES (NEWID(), 'Polizas', 'ERROR', SYSTEM_USER, ERROR_MESSAGE());

    THROW;
END CATCH;
END;

--HISTORIAL SINIESTROS 
CREATE PROCEDURE HistorialSiniestros
    @cliente_id UNIQUEIDENTIFIER = NULL,
    @pais VARCHAR(50) = NULL,
    @tipo_poliza VARCHAR(50) = NULL
AS
BEGIN
    SELECT 
        S.siniestro_id,
        S.fecha_reporte,
        S.tipo_siniestro,
        S.monto_estimado,
        S.estado_siniestro,
        S.descripcion,
        P.poliza_id,
        P.tipo_poliza,
        C.cliente_id,
        C.nombre_completo,
        C.pais
    FROM Siniestros S
    INNER JOIN Polizas P ON S.poliza_id = P.poliza_id
    INNER JOIN Clientes C ON P.cliente_id = C.cliente_id
    WHERE (@cliente_id IS NULL OR C.cliente_id = @cliente_id)
      AND (@pais IS NULL OR C.pais = @pais)
      AND (@tipo_poliza IS NULL OR P.tipo_poliza = @tipo_poliza);

    INSERT INTO Auditorias (auditoria_id, tabla_afectada, accion, usuario, detalles_cambio)
    VALUES (
        NEWID(),
        'Siniestros',
        'CONSULTA',
        SYSTEM_USER,
        CONCAT('Consulta de historial. Cliente: ', ISNULL(CAST(@cliente_id AS VARCHAR(36)), 'TODOS'),
               ', País: ', ISNULL(@pais, 'TODOS'),
               ', Tipo de póliza: ', ISNULL(@tipo_poliza, 'TODOS'))
    );
END;

--REPORTE DESEMPEÑO REGIONAL 
--MONTO ASEGURADO
CREATE PROCEDURE MontoAsegurado
    @pais VARCHAR(50) = NULL,
    @cobertura VARCHAR(100) = NULL
AS
BEGIN
    SELECT 
        C.pais,
        P.cobertura,
        SUM(P.prima_anual) AS MontoTotalAsegurado,
        COUNT(P.poliza_id) AS NumeroPolizas
    FROM Polizas P
    INNER JOIN Clientes C ON P.cliente_id = C.cliente_id
    WHERE (@pais IS NULL OR C.pais = @pais)
      AND (@cobertura IS NULL OR P.cobertura = @cobertura)
    GROUP BY C.pais, P.cobertura;

    INSERT INTO Auditorias (auditoria_id, tabla_afectada, accion, usuario, detalles_cambio)
    VALUES (NEWID(), 'Polizas', 'CONSULTA', SYSTEM_USER,
            CONCAT('Reporte de monto asegurado. País: ', ISNULL(@pais,'TODOS'),
                   ', Cobertura: ', ISNULL(@cobertura,'TODAS')));
END;

--DESCUENTO COORPORATIVO
CREATE PROCEDURE AplicarDescuentoCorporativo
    @region VARCHAR(50) = NULL,
    @anios_antiguedad INT = NULL,
    @porcentaje_descuento DECIMAL(5,2) = 5
AS
BEGIN
BEGIN TRY
    BEGIN TRANSACTION;

    UPDATE Polizas
    SET prima_anual = prima_anual - (prima_anual * (@porcentaje_descuento / 100))
    WHERE (@region IS NULL OR region = @region)
      AND (@anios_antiguedad IS NULL OR EXISTS (
            SELECT 1 
            FROM Clientes C
            WHERE C.cliente_id = Polizas.cliente_id
              AND DATEDIFF(YEAR, C.fecha_registro, GETDATE()) >= @anios_antiguedad
          ));

    INSERT INTO Auditorias (auditoria_id, tabla_afectada, accion, usuario, detalles_cambio)
    VALUES (NEWID(), 'Polizas', 'ACTUALIZACION', SYSTEM_USER,
            CONCAT('Descuento aplicado: ', @porcentaje_descuento, '%. Región: ', ISNULL(@region,'TODAS'),
                   '. Antigüedad mínima: ', ISNULL(CAST(@anios_antiguedad AS VARCHAR(5)),'TODOS')));

    COMMIT;
    PRINT 'Descuentos aplicados correctamente.';
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK;

    INSERT INTO Auditorias (auditoria_id, tabla_afectada, accion, usuario, detalles_cambio)
    VALUES (NEWID(), 'Polizas', 'ERROR', SYSTEM_USER, ERROR_MESSAGE());

    THROW;
END CATCH;
END;

