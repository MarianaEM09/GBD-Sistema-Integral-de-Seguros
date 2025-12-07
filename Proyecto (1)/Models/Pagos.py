# CREATE TABLE dbo.Pagos (
#     pago_id INT PRIMARY KEY,
#     poliza_id INT NOT NULL,
#     fecha_pago DATE,
#     monto DECIMAL(10,2),
#     metodo_pago VARCHAR(30),
#     estado_pago VARCHAR(20),
#     FOREIGN KEY (poliza_id) REFERENCES dbo.Polizas(poliza_id)
# );
from pydantic import BaseModel
from datetime import date
from pyparsing import Optional
class Pago(BaseModel):
    pago_id: int
    poliza_id: int
    fecha_pago: Optional[date] = None
    monto: Optional[float] = None
    metodo_pago: Optional[str] = None
    estado_pago: Optional[str] = None