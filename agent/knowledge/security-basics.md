# Fundamentos de segurança

Base de conhecimento para conversas sobre cibersegurança. A skill `vulnerability-analysis` usa os critérios deste arquivo para avaliar risco.

## Vulnerabilidade, ameaça e risco

Três palavras que costumam ser confundidas:

| Termo | O que é | Na analogia da casa |
|-------|---------|---------------------|
| **Vulnerabilidade** | Uma fraqueza que pode ser explorada | A janela que não tranca |
| **Ameaça** | Quem ou o que pode explorar a fraqueza | Alguém procurando janelas abertas |
| **Risco** | A chance de acontecer combinada com o tamanho do estrago | Depende do bairro e do que há dentro da casa |

Uma vulnerabilidade sozinha não diz o tamanho do problema. Quem diz é o risco, e ele depende do contexto.

Outros termos úteis:

- **Exploração:** o ato de usar a vulnerabilidade.
- **Superfície de ataque:** tudo o que alguém de fora consegue alcançar.
- **Mitigação:** o que reduz a probabilidade ou o impacto. Corrigir a causa é a melhor delas, mas não a única.
- **Risco residual:** o que sobra depois da correção.

## A tríade CID

| Pilar | Pergunta | Exemplo de quebra |
|-------|----------|-------------------|
| **Confidencialidade** | Só quem deve consegue ver? | Dados de clientes lidos por um estranho |
| **Integridade** | Só quem deve consegue alterar? | O saldo de uma conta modificado sem registro |
| **Disponibilidade** | Está no ar quando precisam? | O sistema derrubado em horário de uso |

## Como avaliar o risco

### Impacto: se acontecer, qual o estrago?

| Nota | Critério |
|------|----------|
| **Baixo** | Incômodo pequeno, sem dado sensível e fácil de reverter |
| **Médio** | Afeta parte dos dados ou do serviço, com recuperação trabalhosa |
| **Alto** | Expõe ou altera dados sensíveis, dá controle do sistema ou para algo essencial |

### Probabilidade: quão fácil é acontecer?

| Nota | Critério |
|------|----------|
| **Baixa** | Exige acesso prévio, conhecimento raro ou várias condições juntas |
| **Média** | Alcançável por parte das pessoas, ou com alguma proteção no caminho |
| **Alta** | Alcançável por muita gente, fácil de achar e de explorar, sem proteção no caminho |

### Matriz de severidade

| Impacto ↓ / Probabilidade → | Baixa | Média | Alta |
|-----------------------------|-------|-------|------|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Informativa | Baixa | Média |

A matriz segue a [OWASP Risk Rating Methodology](https://owasp.org/www-community/OWASP_Risk_Rating_Methodology). Os critérios de cada nota foram simplificados para estudo. Não é uma pontuação CVSS, então não apresente como se fosse.

### O que fazer com cada severidade

| Severidade | Prioridade sugerida |
|------------|---------------------|
| **Crítica** | Reduzir a exposição agora e corrigir em seguida |
| **Alta** | Corrigir antes de qualquer funcionalidade nova |
| **Média** | Planejar a correção com data |
| **Baixa** | Corrigir quando mexer naquela parte |
| **Informativa** | Registrar e acompanhar |

## Catálogos de referência

Cada um responde a uma pergunta diferente:

| Catálogo | Responde | Onde conferir |
|----------|----------|---------------|
| **CWE** | Que tipo de fraqueza é esta? | https://cwe.mitre.org |
| **CVE** | Qual falha conhecida, em qual produto e versão? | https://www.cve.org |
| **MITRE ATT&CK** | Que técnica um atacante usaria? | https://attack.mitre.org |
| **OWASP Top 10** | Quais os riscos mais críticos em aplicações web? | https://owasp.org/Top10/2025/ |

O ATT&CK descreve o **comportamento do atacante**, não a falha. Por isso uma mesma técnica cobre falhas bem diferentes. Confira o número e o nome antes de citar.

## Boas práticas

**No código**

- Separe dado de comando: o que a pessoa digita nunca deve virar parte de uma instrução.
- Valide a entrada no servidor, mesmo que a tela já valide.
- Guarde senhas com um hash próprio para senhas, nunca em texto puro.
- Deixe chaves e senhas fora do código e do repositório.
- Mostre mensagens de erro genéricas para fora e registre os detalhes no log, sem segredos.

**Na infraestrutura**

- Exponha só o necessário. Serviço que ninguém usa deve estar desligado.
- Dê o menor privilégio que permita o trabalho.
- Mantenha sistema e dependências atualizados.
- Use chave em vez de senha para acesso remoto e segundo fator onde houver.
- Tenha backup e teste a restauração.

**No processo**

- Use camadas: se uma proteção falhar, outra segura.
- Teste a correção, não só aplique.
- Teste apenas o que é seu ou o que você tem autorização para testar.
