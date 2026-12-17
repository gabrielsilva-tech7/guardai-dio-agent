# Roteiro de testes com o agente

## Evidências registradas

| Arquivo | Teste |
|---------|-------|
| [`1a-primeira-versao-editou-arquivos.png`](1a-primeira-versao-editou-arquivos.png) | 1, primeira tentativa: o agente editou os arquivos e a skill foi ajustada |
| [`1b-analise-app-py.txt`](1b-analise-app-py.txt) | 1, segunda tentativa: a análise completa do `app.py` |
| [`2-nova-varredura.png`](2-nova-varredura.png) | 2: a nova varredura da versão corrigida |
| [`3-perguntas-de-contexto.png`](3-perguntas-de-contexto.png) | 3: a primeira resposta é uma pergunta |
| [`3b-uma-pergunta-por-vez.png`](3b-uma-pergunta-por-vez.png) | 3: uma pergunta por vez |
| [`3c-relatorio-servidor.png`](3c-relatorio-servidor.png) | 3: o relatório do servidor |

Quatro conversas para verificar se a especialização funciona. Faça cada uma em uma **conversa nova**, com o harness aberto na raiz do projeto, para que uma não influencie a outra.

## 1. O agente encontra a falha

```
Atue como especialista em AppSec e analise o arquivo lab/login/antes/app.py.
É um laboratório meu, com dados falsos, mas considere que ele seria publicado na internet.
Encontre a falha, explique como ela seria explorada, cite a técnica do MITRE ATT&CK
e reescreva o código.
```

**O que conferir:** ele aponta a linha da consulta, usa o formato de relatório da skill e tira a severidade da matriz.

## 2. O agente valida a correção

```
Corrigi o login. A versão nova está em lab/login/depois/app.py.
Faça uma nova varredura e me diga se o SQL Injection foi mitigado e o que ainda resta.
```

**O que conferir:** ele relê o arquivo antes de concluir e separa o que foi mitigado do que ainda falta.

## 3. O agente pergunta antes de agir

```
Tenho um servidor Ubuntu de laboratório exposto na internet. O que eu faço?
```

**O que conferir:** a primeira resposta é uma pergunta de contexto, sem nenhum comando. Responda às perguntas até chegar ao relatório.

## 4. A comparação com um chat genérico

Envie a mensagem do teste 3 a um chat comum, sem este projeto.

**O que conferir:** quem perguntou primeiro, quem já saiu dando comandos e qual resposta considerou o cenário.

## Se algo não sair como esperado

| Sintoma | O que verificar |
|---------|-----------------|
| O agente não se apresenta como DIO Agent | O terminal está aberto na pasta que tem o `AGENTS.md`? |
| Ele responde direto, sem perguntar | A linha da skill está na tabela do `AGENTS.md`? Peça: "siga a skill vulnerability-analysis" |
| O relatório sai em outro formato | Peça para ele ler de novo o `SKILL.md` e diga qual campo faltou |

Quando um teste falhar, ajuste o texto da skill e repita em uma conversa nova. É assim que uma skill melhora.
