import uuid
from app import db

class Poliza(db.Model):
    __tablename__ = 'Polizas'
    __table_args__ = {'schema': 'dbo'}

    poliza_id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    cliente_id = db.Column(db.String(36), db.ForeignKey('dbo.Clientes.cliente_id'), nullable=False)
    tipo_poliza = db.Column(db.String(50), nullable=False)
    cobertura = db.Column(db.String(100))
    prima_anual = db.Column(db.Numeric(10, 2))
    fecha_inicio = db.Column(db.Date)
    fecha_fin = db.Column(db.Date)
    estado_poliza = db.Column(db.String(20))
    region = db.Column(db.String(50))

    # Relaciones
    siniestros = db.relationship('Siniestro', back_populates='poliza', lazy=True)
    pagos = db.relationship('Pago', back_populates='poliza', lazy=True)

    def to_dict(self):
        return {
            'poliza_id': self.poliza_id,
            'cliente_id': self.cliente_id,
            'nombre_completo': self.cliente.nombre_completo if self.cliente else 'N/A',
            'tipo_poliza': self.tipo_poliza,
            'cobertura': self.cobertura,
            'prima_anual': float(self.prima_anual) if self.prima_anual else 0,
            'estado': self.estado_poliza,
            'region': self.region,
            'vigencia': f"{self.fecha_inicio} - {self.fecha_fin}"
        }
