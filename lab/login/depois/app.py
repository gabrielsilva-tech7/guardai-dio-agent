"""Login de laboratório. Use somente na sua própria máquina."""

import sqlite3

from flask import Flask, request
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)


def criar_banco():
    conexao = sqlite3.connect(":memory:", check_same_thread=False)
    conexao.execute("CREATE TABLE usuarios (email TEXT PRIMARY KEY, senha_hash TEXT NOT NULL)")
    conexao.execute(
        "INSERT INTO usuarios VALUES (?, ?)",
        ("ana@lab.local", generate_password_hash("senha-de-teste")),
    )
    conexao.commit()
    return conexao


banco = criar_banco()


def autenticar(email, senha):
    # O "?" separa dado de comando: o banco nunca interpreta o e-mail como SQL.
    usuario = banco.execute(
        "SELECT senha_hash FROM usuarios WHERE email = ?", (email,)
    ).fetchone()
    return usuario is not None and check_password_hash(usuario[0], senha)


@app.post("/login")
def login():
    email = request.form.get("email", "")
    senha = request.form.get("senha", "")
    if autenticar(email, senha):
        return {"mensagem": "Login realizado"}
    return {"mensagem": "E-mail ou senha inválidos"}, 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
