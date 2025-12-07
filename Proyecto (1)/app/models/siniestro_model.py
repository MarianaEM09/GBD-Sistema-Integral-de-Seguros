import uuid
from app import db

class Siniestro(db.Model):
    __tablename__ = 'Siniestros'
    __table_args__ = {'schema': 'dbo'}

    siniestro_id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    poliza_id = db.Column(db.String(36), db.ForeignKey('dbo.Polizas.poliza_id'), nullable=False)
    fecha_reporte = db.Column(db.Date)
    tipo_siniestro = db.Column(db.String(50))
    monto_estimado = db.Column(db.Numeric(10, 2))
    estado_siniestro = db.Column(db.String(20))
    descripcion = db.Column(db.String(200))
    agente_id = db.Column(db.String(36), db.ForeignKey('dbo.Agentes.agente_id'), nullable=True)

    # Relación explícita con Poliza
    poliza = db.relationship('Poliza', back_populates='siniestros')

    
