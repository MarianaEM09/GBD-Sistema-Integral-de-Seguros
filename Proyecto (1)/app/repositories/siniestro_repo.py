from app import db
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import text

class SiniestroRepository:
    @staticmethod
    def get_all():
        return db.session.execute(
            text("SELECT * FROM dbo.Siniestros")
        ).fetchall()

    @staticmethod
    def get_by_id(siniestro_id):
        return db.session.execute(
            text("SELECT * FROM dbo.Siniestros WHERE siniestro_id = :id"),
            {"id": siniestro_id}
        ).fetchone()

    @staticmethod
    def create(data):
        try:
            db.session.execute(
                text("""
                    EXEC sp_InsertarSiniestroSeguro 
                        @poliza_id=:poliza_id,
                        @tipo_siniestro=:tipo_siniestro,
                        @monto_estimado=:monto_estimado,
                        @descripcion=:descripcion,
                        @agente_id=:agente_id
                """),
                {
                    "poliza_id": data["poliza_id"],
                    "tipo_siniestro": data["tipo_siniestro"],
                    "monto_estimado": data["monto_estimado"],
                    "descripcion": data["descripcion"],
                    "agente_id": data["agente_id"]
                }
            )
            db.session.commit()

            # 🔍 Verificar si realmente se insertó un siniestro hoy para esa póliza
            result = db.session.execute(
                text("""
                    SELECT COUNT(*) 
                    FROM dbo.Siniestros 
                    WHERE poliza_id = :id 
                      AND CAST(fecha_reporte AS DATE) = CAST(GETDATE() AS DATE)
                """),
                {"id": data["poliza_id"]}
            )
            count = result.scalar()

            return count > 0
        except SQLAlchemyError as e:
            db.session.rollback()
            print(f"Error creando siniestro: {e}")
            return False

    @staticmethod
    def update(siniestro_id, data):
        try:
            db.session.execute(
                text("""
                    UPDATE dbo.Siniestros
                    SET poliza_id=:poliza_id,
                        fecha_reporte=:fecha_reporte,
                        tipo_siniestro=:tipo_siniestro,
                        monto_estimado=:monto_estimado,
                        estado_siniestro=:estado_siniestro,
                        descripcion=:descripcion,
                        agente_id=:agente_id
                    WHERE siniestro_id=:id
                """),
                {
                    "id": siniestro_id,
                    "poliza_id": data["poliza_id"],
                    "fecha_reporte": data.get("fecha_reporte"),
                    "tipo_siniestro": data.get("tipo_siniestro"),
                    "monto_estimado": data.get("monto_estimado"),
                    "estado_siniestro": data.get("estado_siniestro"),
                    "descripcion": data.get("descripcion"),
                    "agente_id": data.get("agente_id")
                }
            )
            db.session.commit()
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            print(f"Error actualizando siniestro: {e}")
            return False

    @staticmethod
    def delete(siniestro_id):
        try:
            db.session.execute(
                text("DELETE FROM dbo.Siniestros WHERE siniestro_id=:id"),
                {"id": siniestro_id}
            )
            db.session.commit()
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            print(f"Error eliminando siniestro: {e}")
            return False
