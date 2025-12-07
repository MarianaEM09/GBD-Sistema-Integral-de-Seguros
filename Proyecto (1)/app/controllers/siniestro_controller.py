from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.repositories.siniestro_repo import SiniestroRepository
from app.repositories.poliza_repo import PolizaRepository
from app.repositories.agente_repo import AgenteRepository

siniestro_bp = Blueprint('siniestro_bp', __name__, url_prefix='/siniestros')

@siniestro_bp.route('/')
@login_required
def index():
    siniestros = SiniestroRepository.get_all()
    return render_template('siniestros/index.html', siniestros=siniestros)

@siniestro_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        data = request.form.to_dict()

        if data.get('monto_estimado') == '':
            data['monto_estimado'] = None
        if data.get('fecha_reporte') == '':
            data['fecha_reporte'] = None

        result = SiniestroRepository.create(data)
        if result:
            flash('Siniestro registrado exitosamente', 'success')
            return redirect(url_for('siniestro_bp.index'))
        else:
            flash('Error al registrar el siniestro. Revisar Auditoría de Fallos.', 'danger')

    polizas = PolizaRepository.get_all()
    agentes = AgenteRepository.get_all()
    return render_template('siniestros/create.html', polizas=polizas, agentes=agentes)

@siniestro_bp.route('/edit/<siniestro_id>', methods=['GET', 'POST'])
@login_required
def edit(siniestro_id):
    siniestro = SiniestroRepository.get_by_id(siniestro_id)
    if not siniestro:
        return redirect(url_for('siniestro_bp.index'))

    if request.method == 'POST':
        data = request.form.to_dict()

        if data.get('monto_estimado') == '':
            data['monto_estimado'] = None
        if data.get('fecha_reporte') == '':
            data['fecha_reporte'] = None

        SiniestroRepository.update(siniestro_id, data)
        flash('Siniestro actualizado exitosamente', 'success')
        return redirect(url_for('siniestro_bp.index'))

    polizas = PolizaRepository.get_all()
    agentes = AgenteRepository.get_all()
    return render_template(
        'siniestros/edit.html',
        siniestro=siniestro,
        polizas=polizas,
        agentes=agentes
    )

@siniestro_bp.route('/delete/<siniestro_id>', methods=['POST'])
@login_required
def delete(siniestro_id):
    SiniestroRepository.delete(siniestro_id)
    flash('Siniestro eliminado', 'warning')
    return redirect(url_for('siniestro_bp.index'))
