from flask import Flask, jsonify
from sqlalchemy import text

# Importamos la configuración y la base de datos
from config import DB_CONFIG
from database.models import db

# Importar rutas (Asegúrate que la carpeta sea 'rutas' con 's' según tu imagen)
from ruta.usuario_ruta import usuario_bp
from ruta.libro_ruta import libro_bp
from ruta.prestamo_ruta import prestamo_bp

def create_app():
    app = Flask(__name__)

    # =========================
    # Configuración de Base de Datos
    # =========================
    user = DB_CONFIG["user"]
    password = DB_CONFIG["password"]
    host = DB_CONFIG["host"]
    port = DB_CONFIG["port"]
    database = DB_CONFIG["database"]

    # URI de conexión usando psycopg2
    app.config["SQLALCHEMY_DATABASE_URI"] = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    
    # Mejora: Permite que /libros y /libros/ sean tratados igual en Insomnia
    app.url_map.strict_slashes = False

    # Inicializar SQLAlchemy
    db.init_app(app)

    # =========================
    # Registrar Blueprints
    # =========================
    # Se añade url_prefix para organizar la API
    app.register_blueprint(usuario_bp, url_prefix='/usuarios')
    app.register_blueprint(libro_bp, url_prefix='/libros')
    app.register_blueprint(prestamo_bp, url_prefix='/prestamos')

    # =========================
    # Rutas de Estado (Health)
    # =========================
    @app.route("/")
    def home():
        return jsonify({
            "status": "online",
            "project": "Biblioteca SOLID",
            "database_connected": database,
            "message": "Bienvenido al sistema de gestión de biblioteca"
        })

    @app.route("/health")
    def health_check():
        try:
            # Verificación real de conexión a pgAdmin
            db.session.execute(text("SELECT 1"))
            return jsonify({
                "status": "ok", 
                "database": "connected",
                "server_time": "2026-05-13"
            }), 200
        except Exception as e:
            return jsonify({
                "status": "error", 
                "message": "Database connection failed",
                "details": str(e)
            }), 500

    # =========================
    # Inicialización de Tablas
    # =========================
    with app.app_context():
        # Esto crea automáticamente las tablas en pgAdmin si no existen
        db.create_all()

    return app

# =========================
# Ejecución del Servidor
# =========================
if __name__ == "__main__":
    app = create_app()
    # Host 0.0.0.0 para permitir conexiones externas si fuera necesario
    app.run(debug=True, host="0.0.0.0", port=5000)