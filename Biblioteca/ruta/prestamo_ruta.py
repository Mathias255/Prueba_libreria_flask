from flask import Blueprint, request, jsonify
from service.prestamo_service import PrestamoService

prestamo_bp = Blueprint('prestamo_bp', __name__)
service = PrestamoService()

@prestamo_bp.route('/', methods=['GET'])
def get_prestamos():
    return jsonify(service.listar_todos()), 200

@prestamo_bp.route('/<int:id>', methods=['GET'])
def get_prestamo(id):
    res = service.obtener_por_id(id)
    return jsonify(res) if res else (jsonify({"error": "Préstamo no encontrado"}), 404)

@prestamo_bp.route('/', methods=['POST'])
def post_prestamo():
    datos = request.json
    try:
        nuevo = service.crear(datos)
        return jsonify(nuevo), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@prestamo_bp.route('/<int:id>', methods=['PUT'])
def put_prestamo(id):
    # Usado mayormente para registrar la fecha de devolución
    res = service.actualizar(id, request.json)
    return jsonify(res) if res else (jsonify({"error": "Préstamo no encontrado"}), 404)

@prestamo_bp.route('/<int:id>', methods=['DELETE'])
def delete_prestamo(id):
    if service.eliminar(id):
        return jsonify({"mensaje": "Registro de préstamo eliminado"}), 200
    return jsonify({"error": "No se pudo eliminar el registro"}), 404