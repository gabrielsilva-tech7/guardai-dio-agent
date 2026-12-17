"""Login de laboratório. Use somente na sua própria máquina."""

import sqlite3

from flask import Flask, request

app = Flask(__name__)


def criar_banco():
    conexao = sqlite3.connect(":memory:", check_same_thread=False)
    conexao.execute("CREATE TABLE usuarios (email TEXT PRIMARY KEY, senha TEXT NOT NULL)")
    conexao.execute("INSERT INTO usuarios VALUES ('ana@lab.local', 'senha-de-teste')")
    conexao.commit()
    return conexao


banco = criar_banco()


def autenticar(email, senha):
    consulta = f"SELECT email FROM usuarios WHERE email = '{email}' AND senha = '{senha}'"
    usuario = banco.execute(consulta).fetchone()
    return usuario is not None


@app.post("/login")
def login():
    email = request.form.get("email", "")
    senha = request.form.get("senha", "")
    if autenticar(email, senha):
        return {"mensagem": "Login realizado"}
    return {"mensagem": "E-mail ou senha inválidos"}, 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
