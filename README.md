# atividade01-devops

Atividade da disciplina de DevOps (PUCPR).

Integrantes:
- Rafael Mendes Pinto

## Sobre

API em Flask para cadastro de livros, utilizando SQLAlchemy e SQLite.

Rotas:
- `GET /` retorna a lista de integrantes da equipe.
- `GET /livros` lista os livros cadastrados.
- `POST /livros` cria um novo livro.

## Requisitos

- Python 3

## Instalação

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Como rodar a aplicação

```bash
export FLASK_APP=main
flask run
```

A aplicação ficará disponível em `http://127.0.0.1:5000`.

Exemplo de criação de livro:

```bash
curl -X POST http://127.0.0.1:5000/livros \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Clean Code", "autor": "Robert C. Martin", "issn": "1234-5678", "data_publicacao": "2008-08-01T00:00:00", "paginas": 464}'
```

## Como rodar os testes

```bash
pytest -v
```
