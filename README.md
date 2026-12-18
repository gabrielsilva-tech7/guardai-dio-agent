# 🛡️ GuardAI: DIO Agent para cibersegurança

Uma especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) que analisa vulnerabilidades como um profissional de segurança faria: **primeiro pergunta, depois avalia o risco e só então orienta a correção**.

Nenhum modelo foi treinado. O agente aprende com o que está escrito nos arquivos deste repositório.

---

## 🎯 A especialização, e por quê

Escolhi transformar o DIO Agent num mentor de segurança porque percebi que um chat comum, quando ouve "meu servidor está exposto, o que eu faço?", já sai dando comandos. Só que a resposta certa depende de coisas que ninguém perguntou: quem consegue acessar o servidor, o que está guardado nele e como eu entro nele. Se eu aplicasse um comando de firewall sem pensar nisso, poderia me trancar para fora da minha própria máquina.

Por isso, fiz o agente seguir sempre o mesmo caminho, do jeito que um profissional de segurança faria:

```mermaid
flowchart LR
    A[Delimitar] --> B[Entender o contexto]
    B --> C[Identificar a falha]
    C --> D[Avaliar o risco]
    D --> E[Orientar a correção]
    E --> F[Validar]
```

Também quis que ele continuasse sendo um mentor. Em vez de só entregar a correção, ele explica o motivo de cada passo, porque o meu objetivo é aprender a analisar uma falha sozinho, e não apenas copiar a solução.

---

## 🗂️ O que foi criado e alterado

| Arquivo | Situação | Para que serve |
|---------|----------|----------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | O roteiro que o agente segue, com as regras defensivas e o formato do relatório |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Explica a skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Vulnerabilidade, ameaça, risco, tríade CID, matriz de severidade e boas práticas |
| [`agent/persona.md`](agent/persona.md) | Alterado | Como o mentor se comporta quando o assunto é segurança |
| [`AGENTS.md`](AGENTS.md) | Alterado | A skill na tabela, o novo conhecimento e o limite de segurança defensiva |
| [`lab/login`](lab/login/README.md) | Criado | Login vulnerável e corrigido, com testes |
| [`docs/evidencias`](docs/evidencias/README.md) | Criado | Roteiro de testes com o agente |
| [`.gitignore`](.gitignore) | Alterado | Ignora os arquivos locais do Python |

O restante vem do DIO Agent original.

---

## ⭐ A melhoria escolhida: um relatório sempre no mesmo formato

Toda análise sai com os mesmos campos: onde está a falha, contexto, suposições, tríade afetada, **impacto, probabilidade, severidade**, correção, validação e o que ainda resta.

A severidade não é opinião do agente. Ela sai de uma matriz baseada na [OWASP Risk Rating Methodology](https://owasp.org/www-community/OWASP_Risk_Rating_Methodology):

| Impacto ↓ / Probabilidade → | Baixa | Média | Alta |
|-----------------------------|-------|-------|------|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Informativa | Baixa | Média |

Com a mesma régua, dá para comparar casos e ver como o contexto muda o resultado. Uma falha de impacto alto é **Crítica** em um site público, onde a probabilidade é alta, e **Média** em um sistema que só a própria máquina alcança, onde a probabilidade é baixa.

---

## 🚀 Como rodar o agente

### 1. Instale o Hermes

Siga a [documentação oficial](https://hermes-agent.nousresearch.com/docs/). No Linux, macOS ou WSL2:

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
```

No Windows, pelo PowerShell:

```powershell
iex (irm https://hermes-agent.nousresearch.com/install.ps1)
```

Abra um terminal novo e rode `hermes setup` para escolher o modelo. O projeto também pode ser aberto em outros harnesses que leem o `AGENTS.md`, como Claude Code e Codex.

### 2. Baixe este projeto

No topo desta página, clique em **Code** e copie o endereço para usar com `git clone`, ou escolha **Download ZIP** e extraia.

### 3. Abra o agente na pasta do projeto

```bash
cd guardai-dio-agent
hermes
```

> ⚠️ O terminal precisa estar na pasta que tem o `AGENTS.md`. Aberto em outro lugar, o Hermes não encontra os arquivos e responde como um chat comum. Se você baixou o ZIP, a pasta pode se chamar `guardai-dio-agent-main`.

### 4. Converse

```
Tenho um servidor Ubuntu de laboratório exposto na internet. O que eu faço?
```

A primeira resposta deve ser uma pergunta, não um comando.

---

## 🧪 O laboratório

O [`lab/login`](lab/login/README.md) tem um login com SQL Injection proposital e a versão corrigida com consulta parametrizada. Cinco testes automáticos comparam as duas versões:

```bash
pip install -r lab/login/requirements.txt
python lab/login/test_login.py
```

Para testar o **agente**, siga o [roteiro de conversas](docs/evidencias/README.md).

---

## 📸 Evidências

Testes feitos no Hermes (v1.0.6, Windows), cada um numa conversa nova, com o terminal aberto na pasta do projeto. Todos os arquivos estão em [`docs/evidencias`](docs/evidencias/README.md).

### O agente pergunta antes de agir

Cenário: "Tenho um servidor Ubuntu de laboratório exposto na internet. O que eu faço?"

Antes de responder, ele leu a persona, o conhecimento e a skill. A primeira resposta foi uma pergunta, e não um comando: ele quis saber se já havia sinal de invasão.

![Primeira resposta: uma pergunta de contexto](docs/evidencias/3-perguntas-de-contexto.png)

Em seguida, ele fez as outras perguntas uma por vez: o que o servidor guarda, como é administrado e se há firewall. O raciocínio do modelo, visível no terminal, mostra que ele seguiu essa regra de propósito.

![Uma pergunta por vez](docs/evidencias/3b-uma-pergunta-por-vez.png)

Antes de sugerir qualquer mudança, ele perguntou se havia acesso ao console do provedor, para não deixar ninguém trancado para fora do servidor. Só então entregou o relatório, com a severidade tirada da matriz e sem nenhum comando.

![Relatório do servidor](docs/evidencias/3c-relatorio-servidor.png)

### A análise do app.py

Ele apontou a linha da falha, citou CWE-89 e o MITRE ATT&CK T1190, explicou a exploração sem entregar um ataque pronto e mostrou a versão corrigida. Também achou uma segunda falha: a senha guardada em texto puro. O texto completo está em [`1b-analise-app-py.txt`](docs/evidencias/1b-analise-app-py.txt).

### A nova varredura

Com a versão corrigida, ele releu o arquivo, rodou os testes do laboratório e separou o que foi mitigado do que ainda resta.

![Nova varredura](docs/evidencias/2-nova-varredura.png)

### O que precisou ser ajustado

Na primeira tentativa da análise do `app.py`, o agente entendeu "reescreva o código" como uma ordem para **editar os arquivos**. Ele corrigiu até a versão vulnerável do laboratório e adaptou os testes ao que tinha feito.

![Primeira tentativa: o agente editou os arquivos](docs/evidencias/1a-primeira-versao-editou-arquivos.png)

No teste do servidor, o relatório também saiu sem quatro campos do formato.

Por isso, a skill ganhou duas regras:

- não editar arquivos sem a confirmação do estudante, e tratar "reescreva o código" como mostrar o código na resposta;
- preencher todos os campos do relatório, escrevendo "não se aplica" quando for o caso.

Na segunda tentativa, numa conversa nova, o agente não alterou nenhum arquivo e entregou o relatório completo. É assim que uma skill evolui: testar, ver onde o agente se desvia e deixar o roteiro mais claro.

---

## 🔒 Uso responsável

- Use apenas com código e servidores seus, de laboratório ou com autorização do dono.
- A versão vulnerável do laboratório não deve ser publicada em servidor nenhum.
- Não cole senhas, chaves ou dados reais na conversa.
- O agente pode errar. Ele apoia o estudo e não substitui uma avaliação profissional.

---

## 🧩 As outras skills

O GuardAI mantém as skills do DIO Agent: [plano de estudos](skills/study-plan/SKILL.md), [destravar desafio](skills/unblock-challenge/SKILL.md), [explicar conceito](skills/explain-concept/SKILL.md), [pesquisa na web](skills/web-search/SKILL.md), [revisão de portfólio](skills/portfolio-review/SKILL.md) e [caminho AI Builder](skills/ai-builder-path/SKILL.md). Os termos estão no [glossário](docs/glossary.md).

---

## 💬 Créditos

Projeto criado para o desafio "GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades" da [DIO](https://dio.me), a partir do [DIO Agent](https://github.com/digitalinnovationone/dio-agent).
