from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.repositories.auditoria_repo import AuditoriaRepository
from datetime import datetime

auditoria_bp = Blueprint('auditoria_bp', __name__, url_prefix='/auditorias')

# INDEX
@auditoria_bp.route('/')
@login_required
def index():
    auditorias = AuditoriaRepository.get_all()
    return render_template('auditorias/index.html', auditorias=auditorias)

# CREATE
@auditoria_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        data = request.form.to_dict()

        # Manejo de fecha_cambio
        if data.get('fecha_cambio') == '':
            data['fecha_cambio'] = None
        else:
            try:
                # Convierte el string '2025-11-26T19:18' a datetime
                data['fecha_cambio'] = datetime.strptime(data['fecha_cambio'], "%Y-%m-%dT%H:%M")
            except ValueError:
                data['fecha_cambio'] = None

        result = AuditoriaRepository.create(data)
        if result:
            flash('Auditoría registrada exitosamente', 'success')
            return redirect(url_for('auditoria_bp.index'))
        else:
            flash('Error al registrar auditoría. Verifique los datos.', 'danger')

    acciones = ['INSERT', 'UPDATE', 'DELETE']
    return render_template('auditorias/create.html', acciones=acciones)

# EDIT
@auditoria_bp.route('/edit/<auditoria_id>', methods=['GET', 'POST'])
@login_required
def edit(auditoria_id):
    auditoria = AuditoriaRepository.get_by_id(auditoria_id)
    if not auditoria:
        return redirect(url_for('auditoria_bp.index'))

    if request.method == 'POST':
        data = request.form.to_dict()

        # Manejo de fecha_cambio
        if data.get('fecha_cambio') == '':
            data['fecha_cambio'] = None
        else:
            try:
                data['fecha_cambio'] = datetime.strptime(data['fecha_cambio'], "%Y-%m-%dT%H:%M")
            except ValueError:
                data['fecha_cambio'] = None

        AuditoriaRepository.update(auditoria_id, data)
        flash('Auditoría actualizada exitosamente', 'success')
        return redirect(url_for('auditoria_bp.index'))

    acciones = ['INSERT', 'UPDATE', 'DELETE']
    return render_template('auditorias/edit.html', auditoria=auditoria, acciones=acciones)

# DELETE
@auditoria_bp.route('/delete/<auditoria_id>', methods=['POST'])
@login_required
def delete(auditoria_id):
    AuditoriaRepository.delete(auditoria_id)
    flash('Auditoría eliminada', 'warning')
    return redirect(url_for('auditoria_bp.index'))
