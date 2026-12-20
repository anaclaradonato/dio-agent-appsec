# Fundamentos de segurança

Conhecimento de apoio para a skill `vulnerability-analysis`. Serve para o agente explicar conceitos de segurança com precisão e em linguagem simples.

## Conceitos-chave

- **Vulnerabilidade:** uma fraqueza em um código, configuração ou processo que pode ser explorada. Exemplo: uma consulta SQL montada juntando texto digitado pelo usuário.
- **Ameaça:** quem ou o que pode explorar a fraqueza (uma pessoa mal-intencionada, um robô automatizado, um erro humano).
- **Risco:** a chance de uma ameaça explorar uma vulnerabilidade, combinada com o dano que isso causaria.
- **Impacto:** o dano se a exploração acontecer.
- **Probabilidade:** o quão provável e fácil é a exploração, no contexto real.
- **Severidade:** a gravidade final, combinando impacto e probabilidade.

Analogia: uma janela sem trava é a vulnerabilidade. O ladrão é a ameaça. O risco depende de a casa estar numa rua movimentada, de haver algo valioso dentro e de a janela ser fácil de alcançar.

## A tríade CIA

| Pilar | O que protege | Exemplo de falha |
|---|---|---|
| **Confidencialidade** | Só quem deve ver, vê | Vazamento de dados de clientes |
| **Integridade** | Os dados não são alterados indevidamente | Alguém muda o saldo de uma conta |
| **Disponibilidade** | O sistema funciona quando precisa | Um serviço fora do ar por sobrecarga |

## Contexto muda a severidade

A mesma falha pode ter severidades diferentes. Um login vulnerável num laboratório isolado, sem dados reais, é muito menos grave do que o mesmo login exposto à internet com dados de pessoas. Por isso a análise começa perguntando o contexto.

## Boas práticas

- **Mínimo privilégio:** dê a cada usuário e serviço só o acesso de que precisa.
- **Validação de entrada:** nunca confie no que vem de fora.
- **Consultas parametrizadas:** em vez de juntar texto em consultas SQL.
- **Atualizações:** mantenha sistemas e dependências em dia.
- **Segredos fora do código:** senhas e chaves em variáveis de ambiente ou cofres, nunca no repositório.
- **Logs e monitoramento:** para perceber que algo estranho aconteceu.
- **Defesa em camadas:** várias proteções juntas, para que uma falha isolada não derrube tudo.
- **Superfície mínima:** desative serviços e portas que não são necessários.

## Referências

- **OWASP Top 10:** lista das falhas mais comuns em aplicações web.
- **CWE:** catálogo de tipos de fraqueza de software.
- **MITRE ATT&CK:** catálogo de técnicas que atacantes usam.

## Erros comuns

- Achar que "ninguém vai atacar um sistema pequeno". Robôs varrem a internet o tempo todo.
- Confiar só no front-end para validar dados.
- Tratar toda falha como crítica, ou toda falha como inofensiva, sem olhar o contexto.