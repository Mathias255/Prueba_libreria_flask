from repositories.usuario_repository import UsuarioRepository
from database.models import Usuario

class UsuarioService:
    def __init__(self):
        self.repository = UsuarioRepository()

    def listar_todos(self):
        return [u.to_dict() for u in self.repository.get_all()]

    def obtener_por_id(self, id):
        usuario = self.repository.get_by_id(id)
        return usuario.to_dict() if usuario else None

    def crear(self, datos):
        nuevo = Usuario(nombre=datos['nombre'], email=datos['email'])
        return self.repository.save(nuevo).to_dict()

    def actualizar(self, id, datos):
        usuario = self.repository.get_by_id(id)
        if usuario:
            usuario.nombre = datos.get('nombre', usuario.nombre)
            usuario.email = datos.get('email', usuario.email)
            self.repository.update()
            return usuario.to_dict()
        return None

    def eliminar(self, id):
        usuario = self.repository.get_by_id(id)
        if usuario:
            self.repository.delete(usuario)
            return True
        return False