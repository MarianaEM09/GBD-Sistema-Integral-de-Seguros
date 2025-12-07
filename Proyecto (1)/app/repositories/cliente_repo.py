from app import db
from app.models.cliente_model import Cliente
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import text

class ClienteRepository:
    @staticmethod
    def get_all():
        return Cliente.query.all()

    @staticmethod
    def get_by_id(cliente_id):
        return Cliente.query.get(cliente_id)

    @staticmethod
    def create(data):
        try:
            result = db.session.execute(
                text("""
                    EXEC sp_InsertarClienteSeguro
                        @nombre_completo = :nombre_completo,
                        @email = :email,
                        @telefono = :telefono,
                        @direccion = :direccion,
                        @pais = :pais,
                        @tipo_documento = :tipo_documento,
                        @numero_documento = :numero_documento
                """),
                {
                    "nombre_completo": data["nombre_completo"],
                    "email": data["email"],
                    "telefono": data.get("telefono"),
                    "direccion": data.get("direccion"),
                    "pais": data.get("pais"),
                    "tipo_documento": data.get("tipo_documento"),
                    "numero_documento": data.get("numero_documento")
                }
            )
            row = result.fetchone()
            db.session.commit()

            return row and int(row.resultado) == 1
        except SQLAlchemyError as e:
            db.session.rollback()
            print(f"Error creando cliente: {e}")
            return False

    @staticmethod
    def update(cliente_id, data):
        cliente = ClienteRepository.get_by_id(cliente_id)
        if not cliente:
            return False
        try:
            cliente.nombre_completo = data["nombre_completo"]
            cliente.email = data["email"]
            cliente.telefono = data.get("telefono")
            cliente.direccion = data.get("direccion")
            cliente.pais = data.get("pais")
            cliente.tipo_documento = data.get("tipo_documento")
            cliente.numero_documento = data.get("numero_documento")
            db.session.commit()
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            print(f"Error actualizando cliente: {e}")
            return False

    @staticmethod
    def delete(cliente_id):
        cliente = ClienteRepository.get_by_id(cliente_id)
        if not cliente:
            return False
        try:
            db.session.delete(cliente)
            db.session.commit()
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            print(f"Error eliminando cliente: {e}")
            return False
