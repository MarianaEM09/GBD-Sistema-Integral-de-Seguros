from flask import Blueprint, render_template, request, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required
from app.repositories.agente_repo import AgenteRepository
from app import login_manager

auth_bp = Blueprint('auth_bp', __name__)

@login_manager.user_loader
def load_user(user_id):
    return AgenteRepository.get_by_id(user_id)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        password = request.form.get('contrasena')

        user = AgenteRepository.get_by_usuario(usuario)

        if user and user.contrasena == password:
            login_user(user)
            flash('Bienvenido al sistema', 'success')

            # 🔹 Capturamos la ruta original que el usuario intentaba abrir
            next_page = request.args.get('next')
            if not next_page or next_page == '':
                # Si no hay "next", lo mandamos por defecto a agentes
                next_page = url_for('agente_bp.index')

            return redirect(next_page)
        else:
            flash('Usuario o contraseña incorrectos', 'danger')

    return render_template('auth/login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Sesión cerrada', 'info')
    return redirect(url_for('auth_bp.login'))
