# DIO Agent AppSec

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para análise de vulnerabilidades. O agente foi transformado em um mentor de cibersegurança, que primeiro entende o contexto e só depois avalia o risco e orienta a correção.

> Base do projeto: DIO Agent, da Digital Innovation One. Nenhum modelo foi treinado. O agente aprende pelo que está escrito nos arquivos.

## Especialização escolhida e por quê

A especialização escolhida foi **análise de vulnerabilidades**.

Um agente comum, quando recebe um código ou um servidor, costuma responder direto, sem saber o contexto. Só que em segurança o contexto muda tudo: a mesma falha pode ser pouco grave em um laboratório isolado e muito grave em um sistema exposto na internet.

Por isso, o agente foi configurado para fazer o que um profissional de segurança faz:

1. perguntar o contexto antes de agir;
2. avaliar impacto, probabilidade e severidade;
3. orientar a correção;
4. validar depois que a correção foi aplicada.

## Arquivos criados e alterados

| Arquivo | Ação | Para que serve |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro que o agente segue na análise |
| `skills/vulnerability-analysis/README.md` | Criado | Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | Criado | Conceitos de segurança: vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| `agent/persona.md` | Alterado | Foi adicionada a seção "Modo segurança" |
| `AGENTS.md` | Alterado | Foi adicionada a linha da skill na tabela e uma linha na base de conhecimento |
| `app_vulneravel.py` | Criado | Login com SQL Injection |
| `app.py` | Criado e corrigido | Versão usada nos testes, agora com a correção aplicada |
| `prints/` | Criado | Evidências dos testes |

## Como a skill funciona

O agente segue estas etapas:

1. Entende o que será analisado.
2. Levanta o contexto, **uma pergunta por vez** (o que é, onde roda, se está exposto, quais dados guarda).
3. Identifica a vulnerabilidade.
4. Avalia o **impacto**.
5. Avalia a **probabilidade**.
6. Define a **severidade**, combinando impacto e probabilidade.
7. Orienta a correção.
8. Valida depois da correção.

A skill também tem regras defensivas: só analisa código e servidores do próprio estudante ou de laboratório, não entrega receitas de ataque e não altera arquivos sem pedir permissão.

## Como rodar

1. Instalar o Hermes pela [documentação oficial](https://hermes-agent.nousresearch.com/docs). No Windows, pelo PowerShell:
   ```powershell
   iex (irm https://hermes-agent.nousresearch.com/install.ps1)
   ```
2. Baixar este repositório:
   ```powershell
   git clone https://github.com/SEU-USUARIO/dio-agent-appsec
   cd dio-agent-appsec
   ```
3. Abrir a pasta no VS Code e, no terminal **dentro da pasta do projeto**, rodar:
   ```powershell
   hermes
   ```

Importante: o `hermes` precisa ser aberto na pasta do projeto. Em outro lugar, ele não encontra o `AGENTS.md` nem as skills.

## Testes realizados

Todos os testes usaram apenas código de laboratório e cenários próprios.

### Teste 1: código vulnerável (antes da skill)

Foi criado um `app.py` com um login que monta o SQL juntando o que a pessoa digitou. O agente foi usado para achar a falha, explicar a exploração, citar a técnica do MITRE ATT&CK e reescrever o código.

- O agente encontrou o SQL Injection e citou a técnica, explicando que a ligação depende do contexto.
- Ele corrigiu o código com consulta parametrizada.
- Em uma nova varredura, foi confirmado que o SQL Injection foi mitigado.
- Nesse teste, **o agente não perguntou nada sobre o contexto**.

Print de destaque:
 
**Nova varredura: SQL Injection mitigado, mas sem pergunta de contexto e com os riscos em lista solta**
 
<img src="prints/03-antes-nova-varredura.png" width="700">

### Teste 2: o mesmo app.py (depois da skill)

Com a skill criada, o mesmo código foi analisado de novo. Dessa vez o agente leu a skill, o `security-basics.md` e a persona, e **perguntou o contexto antes de analisar**. A análise saiu em sete seções: Contexto, Vulnerabilidade, Impacto, Probabilidade, Severidade, Correção e Validação.

Depois da análise, o agente perguntou se a correção deveria ser feita com dicas ou pronta. Ela só foi aplicada depois da autorização, e o `app_vulneravel.py` não foi alterado. Na revalidação, o SQL Injection foi confirmado como mitigado.

Prints de destaque:
 
**O agente lê a skill e pergunta o contexto antes de analisar**
 
<img src="prints/04-depois-pergunta-contexto.png" width="700">
 
**Análise completa nas sete seções**
 
<img src="prints/05-depois-analise-completa.png" width="700">

### Teste 3: servidor Ubuntu de laboratório

Cenário: "Tenho um servidor Ubuntu de laboratório exposto na internet. Ele está seguro?"

O agente **não respondeu com comandos**. Ele disse que não dava para confirmar a segurança só com aquela informação e fez perguntas de contexto, uma de cada vez (serviços acessíveis e se havia dados importantes). Depois de saber que era um servidor descartável, exposto, com SSH na porta 22 e login por senha, entregou a análise nas sete seções.

Print de destaque:
 
**Perguntas de contexto sobre o servidor, antes de qualquer comando**
 
<img src="prints/08-perguntas.png" width="700">
 
### Todos os prints
 
Os prints de todos os testes estão na pasta [`prints/`](prints/):
 
- `01` a `03`: análise do `app.py` antes da skill
- `04` a `07`: análise do `app.py` depois da skill
- `08` e `09`: cenário do servidor Ubuntu

## Melhoria escolhida

A melhoria escolhida foi **fazer a análise sair sempre no mesmo formato**, com impacto, probabilidade e severidade, para comparar casos.

Para isso, a skill tem uma tabela fixa de severidade (que combina impacto e probabilidade) e um formato de resposta com sete seções, sempre na mesma ordem. Com isso foi possível comparar dois casos bem diferentes:

| | `app.py` (SQL Injection) | Servidor Ubuntu (SSH com senha) |
|---|---|---|
| Contexto | Local, isolado, dados de teste | Exposto à internet, dados de teste |
| Impacto | Baixo | Médio |
| Probabilidade | Baixa | Média |
| Severidade | Baixa | Média (pode subir para alta) |

Uma falha conhecida e grave, o SQL Injection, teve severidade baixa porque estava isolado. Já uma configuração comum, o SSH com senha, teve severidade maior porque o servidor estava exposto. Isso mostra por que o contexto importa na análise.

## Aprendizados

- Uma skill não é um programa. É um roteiro em Markdown que o agente segue.
- Perguntar o contexto antes de agir muda bastante a qualidade da análise.
- Como próximos passos, podem ser criadas uma skill de testes de segurança e uma trilha de estudos em cibersegurança.

## Aviso

Todos os testes foram feitos com código e cenários de laboratório. Nenhum sistema de terceiros foi analisado.
