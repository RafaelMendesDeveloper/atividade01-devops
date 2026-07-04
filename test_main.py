import pytest

from main import create_app
from models import db


@pytest.fixture
def client():
    app = create_app("sqlite:///:memory:")
    app.config["TESTING"] = True
    with app.app_context():
        with app.test_client() as client:
            yield client
        db.session.remove()
        db.drop_all()


def novo_livro(**kwargs):
    livro = {
        "titulo": "Clean Code",
        "autor": "Robert C. Martin",
        "issn": "1234-5678",
        "data_publicacao": "2008-08-01T00:00:00",
        "paginas": 464,
    }
    livro.update(kwargs)
    return livro


def test_raiz_status_code(client):
    resposta = client.get("/")
    assert resposta.status_code == 200


def test_raiz_retorna_integrantes(client):
    resposta = client.get("/")
    assert resposta.get_json() == ["Rafael Mendes Pinto"]


def test_raiz_content_type_json(client):
    resposta = client.get("/")
    assert resposta.content_type == "application/json"


def test_livros_get_lista_vazia(client):
    resposta = client.get("/livros")
    assert resposta.status_code == 200
    assert resposta.get_json() == []


def test_livros_post_cria_livro(client):
    resposta = client.post("/livros", json=novo_livro())
    assert resposta.status_code == 201
    corpo = resposta.get_json()
    assert corpo["titulo"] == "Clean Code"
    assert corpo["paginas"] == 464
    assert corpo["id"] is not None


def test_livros_post_e_get_lista(client):
    client.post("/livros", json=novo_livro(titulo="Refactoring"))
    resposta = client.get("/livros")
    corpo = resposta.get_json()
    assert len(corpo) == 1
    assert corpo[0]["titulo"] == "Refactoring"


def test_livros_post_campos_faltando(client):
    resposta = client.post("/livros", json={"titulo": "Incompleto"})
    assert resposta.status_code == 400


def test_livros_post_data_invalida(client):
    resposta = client.post("/livros", json=novo_livro(data_publicacao="data-errada"))
    assert resposta.status_code == 400


def test_livros_post_paginas_invalida(client):
    resposta = client.post("/livros", json=novo_livro(paginas="muitas"))
    assert resposta.status_code == 400
