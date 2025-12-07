# CREATE TABLE dbo.Polizas (
#     poliza_id INT PRIMARY KEY,
#     cliente_id INT NOT NULL,
#     tipo_poliza VARCHAR(50) NOT NULL,
#     cobertura VARCHAR(100),
#     prima_anual DECIMAL(10,2),
#     fecha_inicio DATE,
#     fecha_fin DATE,
#     estado_poliza VARCHAR(20),
#     region VARCHAR(50),
#     FOREIGN KEY (cliente_id) REFERENCES dbo.Clientes(cliente_id)
# );
from pydantic import BaseModel
from datetime import date
from pyparsing import Optional
class Poliza(BaseModel):
    poliza_id: int
    cliente_id: int
    tipo_poliza: str
    cobertura: Optional[str] = None
    prima_anual: Optional[float] = None
    fecha_inicio: Optional[date] = None
    fecha_fin: Optional[date] = None
    estado_poliza: Optional[str] = None
    region: Optional[str] = None