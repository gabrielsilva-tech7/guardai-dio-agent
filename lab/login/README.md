# Laboratório: login

Um login pequeno, em duas versões, para testar a skill de análise de vulnerabilidades.

> ⚠️ A versão em `antes/` é **vulnerável de propósito**. Ela só aceita conexões da sua própria máquina (`127.0.0.1`) e usa um banco em memória com dados falsos. Não publique em servidor nenhum.

| Arquivo | O que é |
|---------|---------|
| [`antes/app.py`](antes/app.py) | O login que monta o SQL juntando o que a pessoa digitou |
| [`depois/app.py`](depois/app.py) | A versão corrigida |
| [`test_login.py`](test_login.py) | Testes que comparam as duas versões |

## Como rodar os testes

Você precisa do Python 3.9 ou mais novo. A partir da raiz do projeto:

```bash
python -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install -r lab/login/requirements.txt
python lab/login/test_login.py
```

O resultado esperado são 5 testes com `ok`. Um deles **confirma a falha** na versão `antes`, e outro mostra que a mesma entrada é recusada na versão `depois`.

## O que mudou

**1. O SQL Injection.** Na versão `antes`, o texto digitado vira parte do comando SQL. Uma aspa simples encerra o valor, e o que vem depois passa a ser lido como instrução, então dá para tornar a condição sempre verdadeira e entrar sem senha.

```python
# antes
consulta = f"SELECT email FROM usuarios WHERE email = '{email}' AND senha = '{senha}'"

# depois
banco.execute("SELECT senha_hash FROM usuarios WHERE email = ?", (email,))
```

Com a consulta parametrizada, o comando e o dado seguem separados para o banco. A aspa continua lá, mas é só um caractere.

**2. A senha em texto puro.** É outra falha, no mesmo arquivo. A parametrização não resolve essa: se o banco vazasse, as senhas estariam legíveis. A versão `depois` guarda só o hash.

| Falha | CWE | OWASP Top 10:2025 | MITRE ATT&CK |
|-------|-----|-------------------|--------------|
| SQL Injection | [CWE-89](https://cwe.mitre.org/data/definitions/89.html) | [A05 Injection](https://owasp.org/Top10/2025/pt-BR/A05_2025-Injection/) | [T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) |
| Senha em texto puro | [CWE-256](https://cwe.mitre.org/data/definitions/256.html) | | |

A técnica T1190 se aplica quando a aplicação está exposta. Neste laboratório, que só responde à própria máquina, ela descreve o que aconteceria se o código fosse publicado.

## O que ainda resta

A versão `depois` corrige as duas falhas acima, mas não está pronta para produção. Faltam, por exemplo, limite de tentativas de login, HTTPS, registro de acessos e um tempo de resposta igual para e-mail existente e inexistente.
