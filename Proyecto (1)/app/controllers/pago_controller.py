from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.repositories.pago_repo import PagoRepository
from app.repositories.poliza_repo import PolizaRepository
from flask_login import login_required

pago_bp = Blueprint('pago_bp', __name__, url_prefix='/pagos')

# INDEX
@pago_bp.route('/')
@login_required
def index():
    pagos = PagoRepository.get_all()
    return render_template('pagos/index.html', pagos=pagos)

# CREATE
@pago_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        data = request.form.to_dict()

        # Normalizar valores vacíos
        if data.get('monto') == '':
            data['monto'] = None
        if data.get('fecha_pago') == '':
            data['fecha_pago'] = None

        result = PagoRepository.create(data)
        if result:
            flash('Pago registrado exitosamente', 'success')
            return redirect(url_for('pago_bp.index'))
        else:
            flash('Error al registrar pago. Verifique los datos.', 'danger')

    polizas = PolizaRepository.get_all()
    return render_template('pagos/create.html', polizas=polizas)

# EDIT
@pago_bp.route('/edit/<pago_id>', methods=['GET', 'POST'])
@login_required
def edit(pago_id):
    pago = PagoRepository.get_by_id(pago_id)
    if not pago:
        return redirect(url_for('pago_bp.index'))

    if request.method == 'POST':
        data = request.form.to_dict()

        if data.get('monto') == '':
            data['monto'] = None
        if data.get('fecha_pago') == '':
            data['fecha_pago'] = None

        PagoRepository.update(pago_id, data)
        flash('Pago actualizado exitosamente', 'success')
        return redirect(url_for('pago_bp.index'))

    polizas = PolizaRepository.get_all()
    return render_template('pagos/edit.html', pago=pago, polizas=polizas)

# DELETE
@pago_bp.route('/delete/<pago_id>', methods=['POST'])
@login_required
def delete(pago_id):
    PagoRepository.delete(pago_id)
    flash('Pago eliminado', 'warning')
    return redirect(url_for('pago_bp.index'))
