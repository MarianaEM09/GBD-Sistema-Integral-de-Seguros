# CREATE TABLE dbo.Agentes (
#     agente_id UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
#     nombre_completo VARCHAR(100) NOT NULL,
#     region VARCHAR(50),
#     puesto VARCHAR(50),
#     usuario VARCHAR(50) UNIQUE NOT NULL,
#     contrasena VARCHAR(100) NOT NULL,
#     fecha_ingreso DATE,
#     estado VARCHAR(20)
# );

import uuid
from flask_login import UserMixin
from app import db

class Agente(UserMixin, db.Model):
    __tablename__ = 'Agentes'
    __table_args__ = {'schema': 'dbo'}

    agente_id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    nombre_completo = db.Column(db.String(100), nullable=False)
    region = db.Column(db.String(50))
    puesto = db.Column(db.String(50))
    usuario = db.Column(db.String(50), unique=True, nullable=False)
    contrasena = db.Column(db.String(100), nullable=False)
    fecha_ingreso = db.Column(db.Date)
    estado = db.Column(db.String(20))

    def to_dict(self):
        return {
            'agente_id': self.agente_id,
            'nombre_completo': self.nombre_completo,
            'region': self.region,
            'puesto': self.puesto,
            'usuario': self.usuario,
            'fecha_ingreso': str(self.fecha_ingreso) if self.fecha_ingreso else None,
            'estado': self.estado
        }
    
    def get_id(self):
        return self.agente_id