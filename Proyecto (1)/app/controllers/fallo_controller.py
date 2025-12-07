from flask import Blueprint, render_template
from app.repositories.fallo_repo import AuditoriaFallosRepository

fallos_bp = Blueprint('fallos_bp', __name__, url_prefix='/fallos')

@fallos_bp.route('/')
def index():
    fallos = AuditoriaFallosRepository.get_all()
    return render_template('fallos/index.html', fallos=fallos)
