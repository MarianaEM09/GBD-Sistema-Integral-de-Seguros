from app import db
from sqlalchemy import text

class AuditoriaFallosRepository:
    @staticmethod
    def get_all():
        return db.session.execute(
            text("SELECT * FROM AuditoriaFallos ORDER BY fecha_error ASC")
        ).fetchall()
