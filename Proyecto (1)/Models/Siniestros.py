# CREATE TABLE dbo.Siniestros (
#     siniestro_id INT PRIMARY KEY,
#     poliza_id INT NOT NULL,
#     fecha_reporte DATE,
#     tipo_siniestro VARCHAR(50),
#     monto_estimado DECIMAL(10,2),
#     estado_siniestro VARCHAR(20),
#     descripcion VARCHAR(200),
#     agente_id INT,
#     FOREIGN KEY (poliza_id) REFERENCES dbo.Polizas(poliza_id),
#     FOREIGN KEY (agente_id) REFERENCES dbo.Agentes(agente_id)
# );
from pydantic import BaseModel
from datetime import date
from pyparsing import Optional  
class Siniestro(BaseModel):
    siniestro_id: int
    poliza_id: int
    fecha_reporte: Optional[date] = None
    tipo_siniestro: Optional[str] = None
    monto_estimado: Optional[float] = None
    estado_siniestro: Optional[str] = None
    descripcion: Optional[str] = None
    agente_id: Optional[int] = None
