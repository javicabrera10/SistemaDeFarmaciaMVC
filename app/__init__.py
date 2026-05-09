from flask import Flask
from app.routes.base_routes import main_bp
from app.routes.medicamento_routes import medicamento_bp
from app.config import Config

from app.extensions import db

def create_app():
    #flask usa name para ubicar rutas de archivos
    app = Flask(__name__)
    #“Tomá todos los atributos de la clase Config y usalos como configuración”
    app.config.from_object(Config)

    # Inicializar extensiones
    db.init_app(app)

    # Registrar blueprints
    
    app.register_blueprint(main_bp)#main es el index.html 
    app.register_blueprint(medicamento_bp)

    return app