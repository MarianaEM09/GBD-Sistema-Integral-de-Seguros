# CREATE TABLE dbo.Auditorias (
#     auditoria_id INT PRIMARY KEY,
#     tabla_afectada VARCHAR(50),
#     accion VARCHAR(20),
#     usuario VARCHAR(50),
#     fecha_cambio DATETIME DEFAULT GETDATE(),
#     detalles_cambio TEXT
# );
from pydantic import BaseModel
from datetime import datetime
from pyparsing import Optional
class Auditoria(BaseModel):
    auditoria_id: int
    tabla_afectada: Optional[str] = None
    accion: Optional[str] = None
    usuario: Optional[str] = None
    fecha_cambio: Optional[datetime] = None
    detalles_cambio: Optional[str] = None