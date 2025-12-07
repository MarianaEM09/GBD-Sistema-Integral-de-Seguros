from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.repositories.agente_repo import AgenteRepository 

agente_bp = Blueprint('agente_bp', __name__, url_prefix='/agentes')


@agente_bp.route('/')
@login_required
def index():
    agentes = AgenteRepository.get_all()
    return render_template('agentes/index.html', agentes=agentes)


@agente_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        data = request.form.to_dict()
        if data.get('fecha_ingreso') == '':
            data['fecha_ingreso'] = None
            
        result = AgenteRepository.create(data)
        if result:
            flash('Agente creado exitosamente', 'success')
            return redirect(url_for('agente_bp.index'))
        else:
            flash('Error al crear agente. El usuario podría ya existir.', 'danger')
    
    puestos = ['Ejecutivo', 'Supervisor', 'Gerente']
    regiones = ['México', 'EEUU']
    return render_template('agentes/create.html', puestos=puestos, regiones=regiones)

@agente_bp.route('/edit/<agente_id>', methods=['GET', 'POST'])
@login_required
def edit(agente_id):
    agente = AgenteRepository.get_by_id(agente_id)
    if not agente:
        return redirect(url_for('agente_bp.index'))

    if request.method == 'POST':
        data = request.form.to_dict()
        if data.get('fecha_ingreso') == '':
            data['fecha_ingreso'] = None
            
        AgenteRepository.update(agente_id, data)
        flash('Agente actualizado exitosamente', 'success')
        return redirect(url_for('agente_bp.index'))
    
    puestos = ['Ejecutivo', 'Supervisor', 'Gerente']
    regiones = ['México', 'EEUU']
    return render_template('agentes/edit.html', agente=agente, puestos=puestos, regiones=regiones)

@agente_bp.route('/delete/<agente_id>', methods=['POST'])
@login_required
def delete(agente_id):
    AgenteRepository.delete(agente_id)
    flash('Agente eliminado', 'warning')
    return redirect(url_for('agente_bp.index'))
