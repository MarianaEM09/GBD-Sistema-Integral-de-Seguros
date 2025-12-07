from app import db
from app.models.pago_model import Pago
from sqlalchemy.exc import IntegrityError

class PagoRepository:
    @staticmethod
    def get_all():
        return Pago.query.all()

    @staticmethod
    def get_by_id(pago_id):
        return Pago.query.get(pago_id)

    @staticmethod
    def create(data):
        new_pago = Pago(
            poliza_id=data['poliza_id'],
            fecha_pago=data.get('fecha_pago'),
            monto=data.get('monto'),
            metodo_pago=data.get('metodo_pago'),
            estado_pago=data.get('estado_pago')
        )
        try:
            db.session.add(new_pago)
            db.session.commit()
            return new_pago
        except IntegrityError:
            db.session.rollback()
            return None

    @staticmethod
    def update(pago_id, data):
        pago = Pago.query.get(pago_id)
        if pago:
            pago.poliza_id = data['poliza_id']
            pago.fecha_pago = data.get('fecha_pago')
            pago.monto = data.get('monto')
            pago.metodo_pago = data.get('metodo_pago')
            pago.estado_pago = data.get('estado_pago')

            db.session.commit()
            return pago
        return None

    @staticmethod
    def delete(pago_id):
        pago = Pago.query.get(pago_id)
        if pago:
            db.session.delete(pago)
            db.session.commit()
            return True
        return False
