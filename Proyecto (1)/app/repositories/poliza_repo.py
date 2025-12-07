from app import db
from app.models.poliza_model import Poliza

class PolizaRepository:
    @staticmethod
    def get_all():
        return Poliza.query.all()

    @staticmethod
    def get_by_id(poliza_id):
        return Poliza.query.get(poliza_id)

    @staticmethod
    def create(data):
        try:
            fecha_ini = data.get('fecha_inicio') if data.get('fecha_inicio') else None
            fecha_fin = data.get('fecha_fin') if data.get('fecha_fin') else None

            nueva_poliza = Poliza(
                cliente_id=data['cliente_id'],
                tipo_poliza=data['tipo_poliza'],
                cobertura=data.get('cobertura'),
                prima_anual=data.get('prima_anual'),
                fecha_inicio=fecha_ini,
                fecha_fin=fecha_fin,
                estado_poliza=data.get('estado_poliza', 'Activa'),
                region=data.get('region')
            )

            db.session.add(nueva_poliza)
            db.session.commit()
            return True
        except Exception as e:
            db.session.rollback()
            print(f"Error creando póliza: {e}")
            return False

    @staticmethod
    def update(poliza_id, data):
        poliza = Poliza.query.get(poliza_id)
        if poliza:
            poliza.cliente_id = data['cliente_id']
            poliza.tipo_poliza = data['tipo_poliza']
            poliza.cobertura = data.get('cobertura')
            poliza.prima_anual = data.get('prima_anual')
            poliza.fecha_inicio = data.get('fecha_inicio')
            poliza.fecha_fin = data.get('fecha_fin')
            poliza.estado_poliza = data.get('estado_poliza')
            poliza.region = data.get('region')

            db.session.commit()
            return poliza
        return None

    @staticmethod
    def delete(poliza_id):
        poliza = Poliza.query.get(poliza_id)
        if poliza:
            if poliza.pagos and len(poliza.pagos) > 0:
                from flask import flash
                flash('No se puede eliminar la póliza porque tiene pagos asociados.', 'danger')
                return False

            db.session.delete(poliza)
            db.session.commit()
            return True
        return False

