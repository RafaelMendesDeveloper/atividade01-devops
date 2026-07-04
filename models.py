from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Livro(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    autor = db.Column(db.String(200), nullable=False)
    issn = db.Column(db.String(50), nullable=False)
    data_publicacao = db.Column(db.DateTime, nullable=False)
    paginas = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "autor": self.autor,
            "issn": self.issn,
            "data_publicacao": self.data_publicacao.isoformat() if self.data_publicacao else None,
            "paginas": self.paginas,
        }
