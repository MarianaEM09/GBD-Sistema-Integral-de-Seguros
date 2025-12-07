import uuid
from app import db

class Auditoria(db.Model):
    __tablename__ = 'Auditorias'
    __table_args__ = {'schema': 'dbo'}

    auditoria_id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    tabla_afectada = db.Column(db.String(50))
    accion = db.Column(db.String(20))
    usuario = db.Column(db.String(50))
    fecha_cambio = db.Column(db.DateTime)
    detalles_cambio = db.Column(db.Text)

    def to_dict(self):
        return {
            'auditoria_id': self.auditoria_id,
            'tabla_afectada': self.tabla_afectada,
            'accion': self.accion,
            'usuario': self.usuario,
            'fecha_cambio': str(self.fecha_cambio) if self.fecha_cambio else None,
            'detalles_cambio': self.detalles_cambio
        }
