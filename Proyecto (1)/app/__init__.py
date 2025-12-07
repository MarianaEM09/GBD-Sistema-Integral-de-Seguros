import os
import urllib.parse
import app
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)

    # --- CONFIGURACIÓN CRÍTICA ---
    app.config['SECRET_KEY'] = 'mi_clave_secreta_super_segura'
    # -----------------------------

    # Construct connection string
    params = urllib.parse.quote_plus(
        f"DRIVER={{{os.getenv('DB_DRIVER')}}};"
        f"SERVER={os.getenv('DB_SERVER')};"
        f"DATABASE={os.getenv('DB_DATABASE')};"
        f"UID={os.getenv('DB_USER')};"
        f"PWD={os.getenv('DB_PASSWORD')}"
    )
    
    app.config['SQLALCHEMY_DATABASE_URI'] = f"mssql+pyodbc:///?odbc_connect={params}"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    from app import models  # 👈 Esto importa todos los modelos definidos en models/__init__.py
    login_manager.init_app(app)
    login_manager.login_view = 'auth_bp.login' # A donde redirigir si no está logueado

    # Importación de Blueprints
    from app.controllers.agente_controller import agente_bp
    from app.controllers.cliente_controller import cliente_bp
    from app.controllers.poliza_controller import poliza_bp
    from app.controllers.siniestro_controller import siniestro_bp
    from app.controllers.pago_controller import pago_bp
    from app.controllers.auditoria_controller import auditoria_bp   
    from app.controllers.auth_controller import auth_bp
    from app.controllers.fallo_controller import fallos_bp 

    # Registro de Blueprints
    app.register_blueprint(agente_bp)
    app.register_blueprint(cliente_bp)
    app.register_blueprint(poliza_bp)
    app.register_blueprint(siniestro_bp)
    app.register_blueprint(pago_bp)
    app.register_blueprint(auditoria_bp)  
    app.register_blueprint(auth_bp)
    app.register_blueprint(fallos_bp)

    @app.route('/')
    def index():
        return render_template('index.html')

    return app

