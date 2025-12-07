from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.repositories.cliente_repo import ClienteRepository 

cliente_bp = Blueprint('cliente_bp', __name__, url_prefix='/clientes')

@cliente_bp.route('/')
@login_required
def index():
    clientes = ClienteRepository.get_all()
    return render_template('clientes/index.html', clientes=clientes)

@cliente_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        data = request.form.to_dict()

        # fecha_registro puede venir vacío
        if data.get('fecha_registro') == '':
            data['fecha_registro'] = None

        result = ClienteRepository.create(data)
        if result:
            flash('Cliente registrado exitosamente', 'success')
            return redirect(url_for('cliente_bp.index'))
        else:
            flash('Error al registrar el cliente. Revisar Auditoría de Fallos.', 'danger')
    
    tipos_documento = ['INE', 'Pasaporte', 'RFC']
    paises = ['México', 'EEUU']
    return render_template('clientes/create.html', tipos_documento=tipos_documento, paises=paises)

@cliente_bp.route('/edit/<cliente_id>', methods=['GET', 'POST'])
@login_required
def edit(cliente_id):
    cliente = ClienteRepository.get_by_id(cliente_id)
    if not cliente:
        return redirect(url_for('cliente_bp.index'))

    if request.method == 'POST':
        data = request.form.to_dict()
        if data.get('fecha_registro') == '':
            data['fecha_registro'] = None
            
        result = ClienteRepository.update(cliente_id, data)
        if result:
            flash('Cliente actualizado exitosamente', 'success')
        else:
            flash('Error al actualizar el cliente. Revisar Auditoría de Fallos.', 'danger')
        return redirect(url_for('cliente_bp.index'))
    
    tipos_documento = ['INE', 'Pasaporte', 'RFC']
    paises = ['México', 'EEUU']
    return render_template('clientes/edit.html', cliente=cliente, tipos_documento=tipos_documento, paises=paises)

@cliente_bp.route('/delete/<cliente_id>', methods=['POST'])
@login_required
def delete(cliente_id):
    result = ClienteRepository.delete(cliente_id)
    if result:
        flash('Cliente eliminado', 'warning')
    else:
        flash('Error al eliminar el cliente. Revisar Auditoría de Fallos.', 'danger')
    return redirect(url_for('cliente_bp.index'))
