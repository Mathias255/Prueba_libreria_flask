from flask import Blueprint, request, jsonify
from service.usuario_service import UsuarioService

usuario_bp = Blueprint('usuario_bp', __name__)
service = UsuarioService()

@usuario_bp.route('/', methods=['GET'])
def get_usuarios():
    return jsonify(service.listar_todos()), 200

@usuario_bp.route('/<int:id>', methods=['GET'])
def get_usuario(id):
    res = service.obtener_por_id(id)
    return jsonify(res) if res else (jsonify({"error": "Usuario no encontrado"}), 404)

@usuario_bp.route('/', methods=['POST'])
def post_usuario():
    datos = request.json
    if not datos or 'nombre' not in datos or 'email' not in datos:
        return jsonify({"error": "Faltan campos obligatorios"}), 400
    return jsonify(service.crear(datos)), 201

@usuario_bp.route('/<int:id>', methods=['PUT'])
def put_usuario(id):
    res = service.actualizar(id, request.json)
    return jsonify(res) if res else (jsonify({"error": "Usuario no encontrado"}), 404)

@usuario_bp.route('/<int:id>', methods=['DELETE'])
def delete_usuario(id):
    if service.eliminar(id):
        return jsonify({"mensaje": "Usuario eliminado correctamente"}), 200
    return jsonify({"error": "No se pudo eliminar el usuario"}), 404