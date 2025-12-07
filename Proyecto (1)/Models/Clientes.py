# CREATE TABLE dbo.Clientes (
#     cliente_id INT PRIMARY KEY,
#     nombre_completo VARCHAR(100) NOT NULL,
#     email VARCHAR(100) UNIQUE NOT NULL,
#     telefono VARCHAR(20),
#     direccion VARCHAR(150),
#     pais VARCHAR(50),
#     tipo_documento VARCHAR(20),
#     numero_documento VARCHAR(30),
#     fecha_registro DATE DEFAULT GETDATE()
# );
from pydantic import BaseModel
from datetime import date   
from pyparsing import Optional

class Cliente(BaseModel):
    cliente_id: int
    nombre_completo: str
    email: str
    telefono: Optional[str] = None
    direccion: Optional[str] = None
    pais: Optional[str] = None
    tipo_documento: Optional[str] = None
    numero_documento: Optional[str] = None
    fecha_registro: Optional[date] = None