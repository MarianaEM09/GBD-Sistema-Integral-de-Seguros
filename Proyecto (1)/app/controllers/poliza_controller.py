from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.repositories.poliza_repo import PolizaRepository
from app.repositories.cliente_repo import ClienteRepository
from flask_login import login_required

poliza_bp = Blueprint('poliza_bp', __name__, url_prefix='/polizas')

@poliza_bp.route('/')
@login_required
def index():
    polizas = PolizaRepository.get_all()
    return render_template('polizas/index.html', polizas=polizas)

@poliza_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        data = request.form.to_dict()

        if data.get('prima_anual') == '':
            data['prima_anual'] = None
        if data.get('fecha_inicio') == '':
            data['fecha_inicio'] = None
        if data.get('fecha_fin') == '':
            data['fecha_fin'] = None

       
        cliente = ClienteRepository.get_by_id(data['cliente_id'])
        if cliente:
            data['nombre_completo'] = cliente.nombre_completo

        result = PolizaRepository.create(data)
        if result:
            flash('Póliza creada exitosamente', 'success')
            return redirect(url_for('poliza_bp.index'))
        else:
            flash('Error al crear póliza. Verifique los datos.', 'danger')

    clientes = ClienteRepository.get_all()
    tipos_poliza = ['Vida', 'Auto', 'Salud', 'Hogar', 'Empresarial'] 
    regiones = ['México', 'EEUU']
    return render_template('polizas/create.html', clientes=clientes, tipos_poliza=tipos_poliza, regiones=regiones)

@poliza_bp.route('/edit/<poliza_id>', methods=['GET', 'POST'])
@login_required
def edit(poliza_id):
    poliza = PolizaRepository.get_by_id(poliza_id)
    if not poliza:
        return redirect(url_for('poliza_bp.index'))

    if request.method == 'POST':
        data = request.form.to_dict()

        if data.get('prima_anual') == '':
            data['prima_anual'] = None
        if data.get('fecha_inicio') == '':
            data['fecha_inicio'] = None
        if data.get('fecha_fin') == '':
            data['fecha_fin'] = None

       
        cliente = ClienteRepository.get_by_id(data['cliente_id'])
        if cliente:
            data['nombre_completo'] = cliente.nombre_completo

        PolizaRepository.update(poliza_id, data)
        flash('Póliza actualizada exitosamente', 'success')
        return redirect(url_for('poliza_bp.index'))

    clientes = ClienteRepository.get_all()
    tipos_poliza = ['Vida', 'Auto', 'Salud', 'Hogar', 'Empresarial']
    regiones = ['México', 'EEUU']

    return render_template(
        'polizas/edit.html',
        poliza=poliza,
        clientes=clientes,
        tipos_poliza=tipos_poliza,
        regiones=regiones
    )

@poliza_bp.route('/delete/<poliza_id>', methods=['POST'])
@login_required
def delete(poliza_id):
    result = PolizaRepository.delete(poliza_id)
    if result:
        flash('Póliza eliminada', 'warning')
    # Si no se eliminó, el repositorio ya lanzó el flash con el motivo
    return redirect(url_for('poliza_bp.index'))

