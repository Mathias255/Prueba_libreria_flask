from repositories.libro_repository import LibroRepository
from database.models import Libro

class LibroService:
    def __init__(self):
        self.repository = LibroRepository()

    def listar_todos(self):
        libros = self.repository.get_all()
        return [libro.to_dict() for libro in libros]

    def obtener_por_id(self, id):
        libro = self.repository.get_by_id(id)
        return libro.to_dict() if libro else None

    def crear(self, datos):
        nuevo_libro = Libro(
            titulo=datos['titulo'],
            autor=datos['autor'],
            isbn=datos['isbn']
        )
        return self.repository.save(nuevo_libro).to_dict()

    def actualizar(self, id, datos):
        libro = self.repository.get_by_id(id)
        if libro:
            libro.titulo = datos.get('titulo', libro.titulo)
            libro.autor = datos.get('autor', libro.autor)
            libro.isbn = datos.get('isbn', libro.isbn)
            self.repository.update()
            return libro.to_dict()
        return None

    def eliminar(self, id):
        libro = self.repository.get_by_id(id)
        if libro:
            self.repository.delete(libro)
            return True
        return False