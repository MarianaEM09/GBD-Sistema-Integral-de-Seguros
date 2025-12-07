import uuid
from app import db

class Cliente(db.Model):
    __tablename__ = 'Clientes'
    __table_args__ = {'schema': 'dbo'}

    cliente_id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    nombre_completo = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    telefono = db.Column(db.String(20))
    direccion = db.Column(db.String(150))
    pais = db.Column(db.String(50))
    tipo_documento = db.Column(db.String(20))
    numero_documento = db.Column(db.String(30))
    fecha_registro = db.Column(db.Date, default=db.func.current_date())

    # Relación: Un Cliente tiene muchas Pólizas

    polizas = db.relationship('Poliza', backref='cliente', lazy=True)

    def to_dict(self):
        return {
            'cliente_id': self.cliente_id,
            'nombre_completo': self.nombre_completo,
            'email': self.email,
            'telefono': self.telefono,
            'direccion': self.direccion,
            'pais': self.pais,
            'documento': f"{self.tipo_documento} {self.numero_documento}"
        }