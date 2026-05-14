from flask import Blueprint, request, jsonify
from service.libro_service import LibroService

libro_bp = Blueprint('libro_bp', __name__)
service = LibroService()

@libro_bp.route('/', methods=['GET'])
def get_libros():
    return jsonify(service.listar_todos()), 200

@libro_bp.route('/<int:id>', methods=['GET'])
def get_libro(id):
    res = service.obtener_por_id(id)
    return jsonify(res) if res else (jsonify({"error": "Libro no encontrado"}), 404)

@libro_bp.route('/', methods=['POST'])
def post_libro():
    datos = request.json
    if not datos:
        return jsonify({"error": "Datos inválidos"}), 400
    return jsonify(service.crear(datos)), 201

@libro_bp.route('/<int:id>', methods=['PUT'])
def put_libro(id):
    res = service.actualizar(id, request.json)
    return jsonify(res) if res else (jsonify({"error": "Libro no encontrado"}), 404)

@libro_bp.route('/<int:id>', methods=['DELETE'])
def delete_libro(id):
    if service.eliminar(id):
        return jsonify({"mensaje": "Libro eliminado correctamente"}), 200
    return jsonify({"error": "No se pudo eliminar el libro"}), 404