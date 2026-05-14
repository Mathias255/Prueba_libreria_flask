from database.models import db, Prestamo

class PrestamoRepository:
    def get_all(self):
        return Prestamo.query.all()

    def get_by_id(self, id):
        return Prestamo.query.get(id)

    def save(self, prestamo):
        db.session.add(prestamo)
        db.session.commit()
        return prestamo

    def update(self):
        db.session.commit()

    def delete(self, prestamo):
        db.session.delete(prestamo)
        db.session.commit()