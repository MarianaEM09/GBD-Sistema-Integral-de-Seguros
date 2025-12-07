from app import db
from app.models.auditoria_model import Auditoria
from sqlalchemy.exc import IntegrityError

class AuditoriaRepository:
    @staticmethod
    def get_all():
        return Auditoria.query.all()

    @staticmethod
    def get_by_id(auditoria_id):
        return Auditoria.query.get(auditoria_id)

    @staticmethod
    def create(data):
        new_auditoria = Auditoria(
            tabla_afectada=data.get('tabla_afectada'),
            accion=data.get('accion'),
            usuario=data.get('usuario'),
            fecha_cambio=data.get('fecha_cambio'),
            detalles_cambio=data.get('detalles_cambio')
        )
        try:
            db.session.add(new_auditoria)
            db.session.commit()
            return new_auditoria
        except IntegrityError:
            db.session.rollback()
            return None

    @staticmethod
    def update(auditoria_id, data):
        auditoria = Auditoria.query.get(auditoria_id)
        if auditoria:
            auditoria.tabla_afectada = data.get('tabla_afectada')
            auditoria.accion = data.get('accion')
            auditoria.usuario = data.get('usuario')
            auditoria.fecha_cambio = data.get('fecha_cambio')
            auditoria.detalles_cambio = data.get('detalles_cambio')

            db.session.commit()
            return auditoria
        return None

    @staticmethod
    def delete(auditoria_id):
        auditoria = Auditoria.query.get(auditoria_id)
        if auditoria:
            db.session.delete(auditoria)
            db.session.commit()
            return True
        return False
