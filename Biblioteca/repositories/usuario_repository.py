from database.models import db, Usuario

class UsuarioRepository:
    def get_all(self):
        return Usuario.query.all()

    def get_by_id(self, id):
        return Usuario.query.get(id)

    def save(self, usuario):
        db.session.add(usuario)
        db.session.commit()
        return usuario

    def update(self):
        db.session.commit()

    def delete(self, usuario):
        db.session.delete(usuario)
        db.session.commit()