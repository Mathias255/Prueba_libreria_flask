from repositories.prestamo_repository import PrestamoRepository
from database.models import Prestamo
from datetime import datetime

class PrestamoService:
    def __init__(self):
        self.repository = PrestamoRepository()

    def listar_todos(self):
        return [p.to_dict() for p in self.repository.get_all()]

    def obtener_por_id(self, id):
        p = self.repository.get_by_id(id)
        return p.to_dict() if p else None

    def crear(self, datos):
        # Manejo de fechas: si no viene, usamos "ahora"
        f_prestamo = datetime.fromisoformat(datos['fecha_prestamo']) if 'fecha_prestamo' in datos else datetime.now()
        
        nuevo = Prestamo(
            usuario_id=datos['usuario_id'],
            libro_id=datos['libro_id'],
            fecha_prestamo=f_prestamo
        )
        return self.repository.save(nuevo).to_dict()

    def actualizar(self, id, datos):
        p = self.repository.get_by_id(id)
        if p:
            if 'fecha_devolucion' in datos:
                p.fecha_devolucion = datetime.fromisoformat(datos['fecha_devolucion'])
            self.repository.update()
            return p.to_dict()
        return None

    def eliminar(self, id):
        p = self.repository.get_by_id(id)
        if p:
            self.repository.delete(p)
            return True
        return False