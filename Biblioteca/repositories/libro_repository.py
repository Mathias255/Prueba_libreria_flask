from database.models import db, Libro

class LibroRepository:
    def get_all(self):
        return Libro.query.all()

    def get_by_id(self, libro_id):
        return Libro.query.get(libro_id)

    def save(self, libro):
        db.session.add(libro)
        db.session.commit()
        return libro

    def update(self):
        db.session.commit()

    def delete(self, libro):
        db.session.delete(libro)
        db.session.commit()