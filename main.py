from datetime import datetime

from flask import Flask, jsonify, request

from models import Livro, db


def create_app(database_uri="sqlite:///livros.db"):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = database_uri
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route("/", methods=["GET"])
    def integrantes():
        return jsonify(["Rafael Mendes Pinto"])

    @app.route("/livros", methods=["GET", "POST"])
    def livros():
        if request.method == "POST":
            dados = request.get_json(silent=True) or {}
            campos = ["titulo", "autor", "issn", "data_publicacao", "paginas"]
            faltando = [c for c in campos if c not in dados]
            if faltando:
                return jsonify({"erro": "campos obrigatorios ausentes", "campos": faltando}), 400

            try:
                data_publicacao = datetime.fromisoformat(dados["data_publicacao"])
            except (ValueError, TypeError):
                return jsonify({"erro": "data_publicacao invalida"}), 400

            try:
                paginas = int(dados["paginas"])
            except (ValueError, TypeError):
                return jsonify({"erro": "paginas invalida"}), 400

            livro = Livro(
                titulo=dados["titulo"],
                autor=dados["autor"],
                issn=dados["issn"],
                data_publicacao=data_publicacao,
                paginas=paginas,
            )
            db.session.add(livro)
            db.session.commit()
            return jsonify(livro.to_dict()), 201

        return jsonify([livro.to_dict() for livro in Livro.query.all()])

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
