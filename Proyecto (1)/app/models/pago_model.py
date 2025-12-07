import uuid
from app import db

class Pago(db.Model):
    __tablename__ = 'Pagos'
    __table_args__ = {'schema': 'dbo'}

    pago_id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    poliza_id = db.Column(db.String(36), db.ForeignKey('dbo.Polizas.poliza_id'), nullable=False)
    fecha_pago = db.Column(db.Date)
    monto = db.Column(db.Numeric(10, 2))
    metodo_pago = db.Column(db.String(30))
    estado_pago = db.Column(db.String(20))

    poliza = db.relationship('Poliza', back_populates='pagos')

