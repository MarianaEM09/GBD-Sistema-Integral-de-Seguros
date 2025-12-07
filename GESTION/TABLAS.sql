-- Tabla Clientes
CREATE TABLE dbo.Clientes (
    cliente_id UNIQUEIDENTIFIER PRIMARY KEY,
    nombre_completo VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    telefono VARCHAR(20),
    direccion VARCHAR(150),
    pais VARCHAR(50),
    tipo_documento VARCHAR(20),
    numero_documento VARCHAR(30),
    fecha_registro DATE DEFAULT GETDATE()
);
GO

-- Tabla Polizas
CREATE TABLE dbo.Polizas (
    poliza_id UNIQUEIDENTIFIER PRIMARY KEY,
    cliente_id UNIQUEIDENTIFIER NOT NULL,
    tipo_poliza VARCHAR(50) NOT NULL,
    cobertura VARCHAR(100),
    prima_anual DECIMAL(10,2),
    fecha_inicio DATE,
    fecha_fin DATE,
    estado_poliza VARCHAR(20),
    region VARCHAR(50),
    FOREIGN KEY (cliente_id) REFERENCES dbo.Clientes(cliente_id)
);
GO

-- Tabla Agentes
CREATE TABLE dbo.Agentes (
    agente_id UNIQUEIDENTIFIER PRIMARY KEY,
    nombre_completo VARCHAR(100) NOT NULL,
    region VARCHAR(50),
    puesto VARCHAR(50),
    usuario VARCHAR(50) UNIQUE NOT NULL,
    contrasena VARCHAR(100) NOT NULL,
    fecha_ingreso DATE,
    estado VARCHAR(20)
);
GO

-- Tabla Siniestros
CREATE TABLE dbo.Siniestros (
    siniestro_id UNIQUEIDENTIFIER PRIMARY KEY,
    poliza_id UNIQUEIDENTIFIER NOT NULL,
    fecha_reporte DATE,
    tipo_siniestro VARCHAR(50),
    monto_estimado DECIMAL(10,2),
    estado_siniestro VARCHAR(20),
    descripcion VARCHAR(200),
    agente_id UNIQUEIDENTIFIER,
    FOREIGN KEY (poliza_id) REFERENCES dbo.Polizas(poliza_id),
    FOREIGN KEY (agente_id) REFERENCES dbo.Agentes(agente_id)
);
GO

-- Tabla Pagos
CREATE TABLE dbo.Pagos (
    pago_id UNIQUEIDENTIFIER PRIMARY KEY,
    poliza_id UNIQUEIDENTIFIER NOT NULL,
    fecha_pago DATE,
    monto DECIMAL(10,2),
    metodo_pago VARCHAR(30),
    estado_pago VARCHAR(20),
    FOREIGN KEY (poliza_id) REFERENCES dbo.Polizas(poliza_id)
);
GO

-- Tabla Auditorias
CREATE TABLE dbo.Auditorias (
    auditoria_id UNIQUEIDENTIFIER PRIMARY KEY,
    tabla_afectada VARCHAR(50),
    accion VARCHAR(20),
    usuario VARCHAR(50),
    fecha_cambio DATETIME DEFAULT GETDATE(),
    detalles_cambio TEXT
);
GO
