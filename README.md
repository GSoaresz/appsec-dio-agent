# 🤖 DIO Agent — especialização em AppSec

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Esta versão acrescenta uma especialização em **análise defensiva de vulnerabilidades (Application Security / AppSec)**. O objetivo é transformar o agente em um mentor que orienta análises de vulnerabilidades com autorização explícita, escopo definido, metodologia, evidências e recomendações proporcionais — sem incentivar testes não autorizados nem apresentar hipóteses como fatos.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

Pré-requisitos para esta especialização: **Python 3** para executar o laboratório local e **Hermes Agent configurado** para conversar com o agente. O DIO Agent também pode ser aberto em outros harnesses compatíveis com `AGENTS.md`.

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

Com Hermes configurado, entre na pasta do projeto e inicie a conversa no terminal:

```bash
cd dio-agent
hermes
```

Para pedir uma análise AppSec, informe o objetivo, o ativo, o ambiente e o escopo. Antes de orientar testes, o agente precisa confirmar autorização explícita e limites. Exemplo: “Quero revisar este código com foco em segurança. O ativo é [componente], o ambiente é [laboratório/homologação/produção], tenho autorização de [responsável] e o escopo permite [atividades e limites]. Faça primeiro uma revisão estática; não execute testes.”

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa riscos de aplicações de forma defensiva, com autorização e escopo definidos | "Como posso revisar este trecho de código com foco em segurança?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

## 🛡️ Especialização em análise defensiva de vulnerabilidades

A implementação reúne:

- `skills/vulnerability-analysis/`: skill com processo de autorização e escopo, análise, evidências, impacto, correção, validação e relatório.
- `agent/knowledge/security-basics.md`: base de conhecimento sobre vulnerabilidades, ameaças, riscos, exposição, pilares CIA e princípios de segurança.
- `agent/persona.md`: atualização da persona para incluir a especialização AppSec.
- `AGENTS.md`: registro da skill para que o agente a selecione em conversas pertinentes.
- `docs/templates/vulnerability-report.md`: modelo padronizado de relatório técnico.
- `app.py` e `evidence/app_vulnerable.py`: laboratório didático de login SQLite, com a implementação corrigida e a cópia vulnerável preservada para comparação.

## 🧪 Laboratório de SQL Injection

O laboratório é local, educacional e usa usuários e senhas fictícios. `evidence/app_vulnerable.py` preserva a versão vulnerável, que interpola diretamente os valores de login na consulta SQL. Em `app.py`, a consulta corrigida usa placeholders `?` e passa os valores separadamente em uma tupla.

Para executar cada versão no terminal, a partir da raiz do projeto:

```bash
python3 app.py
```

```bash
python3 evidence/app_vulnerable.py
```

Esses programas são exemplos de laboratório, não serviços de produção. Eles não iniciam servidor web. A execução cria um banco SQLite local junto ao script executado.

Os resultados registrados para este laboratório são:

| Cenário | Versão vulnerável | Versão corrigida |
|---|---|---|
| Credenciais fictícias válidas | Login aceito | Login aceito |
| Usuário inexistente | Login recusado | Não informado separadamente |
| Senha incorreta | Não informado para a versão vulnerável | Login recusado |
| Payload SQL Injection `' OR '1'='1' --` | Login aceito indevidamente | Login recusado |

Esses resultados são os testes documentados pelo solicitante; não implicam que todo sistema ou caminho de código tenha sido testado. A vulnerabilidade original corresponde a **CWE-89** e **OWASP Top 10 2021 A03: Injection**.

## 📝 Relatórios técnicos

O template `docs/templates/vulnerability-report.md` padroniza identificação, escopo, evidências, impacto CIA, probabilidade, severidade, classificações, recomendações, validação e riscos residuais. Ele orienta separar fatos verificados, informações fornecidas pelo solicitante e hipóteses, sem inventar evidências, resultados, pontuações ou classificações.

O relatório deste laboratório está em [`docs/reports/sqli-login-report.md`](docs/reports/sqli-login-report.md). Ele registra a vulnerabilidade original, a parametrização em `app.py`, os resultados informados, limitações e o parecer de mitigação no código corrigido; `evidence/app_vulnerable.py` continua vulnerável intencionalmente.

## 🖼️ Evidências do projeto

As imagens abaixo estão em ordem cronológica e são mantidas como evidências visuais do processo:

1. [Login vulnerável e payload aceito](images/01-sqli-login-bypass.png) — terminal com os resultados do login e trecho da consulta vulnerável.
2. [Relatório técnico — parte 1](images/02-sqli-technical-report-1.png) — identificação, causa, evidências e impacto inicial.
3. [Relatório técnico — parte 2](images/03-sqli-technical-report-2.png) — severidade, classificações, correção e plano de testes.
4. [Relatório técnico — parte 3](images/04-sqli-technical-report-3.png) — limitações, escopo e encerramento do relatório.
5. [Análise AppSec inicial](images/05-initial-appsec-analysis.png) — registro visual da análise inicial do achado.
6. [Correção parametrizada](images/06-sql-parameterized-fix.png) — alteração da consulta para placeholders e parâmetros separados.
7. [Revisão da correção](images/07-remediation-review.png) — revisão do diff da remediação no login.
8. [Testes de regressão SQLi](images/08-sqli-regression-tests.png) — resultados exibidos para credenciais válidas, senha incorreta e payload.
9. [Análise AppSec após correção](images/09-post-fix-appsec-analysis.png) — revisão estática da implementação corrigida e parecer.
10. [Autorização e escopo](images/10-authorization-and-scope.png) — informações solicitadas antes de recomendar procedimentos de teste.

## 🔒 Segurança e limitações

- O laboratório é educacional, local e usa dados fictícios. Não o trate como sistema de produção.
- A versão vulnerável em `evidence/app_vulnerable.py` existe exclusivamente para demonstração e comparação; **não deve ser implantada**.
- Testes em qualquer outro sistema exigem autorização explícita do responsável e escopo definido, incluindo ativos permitidos, ambiente, atividades autorizadas e limites.
- Um teste deste laboratório não comprova a segurança de outros componentes, ambientes ou aplicações.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── .gitignore               Arquivos excluídos do Git
├── app.py                   Laboratório local com login parametrizado
├── agent/
│   ├── persona.md           A personalidade, o tom e a especialização do agente
│   └── knowledge/
│       ├── dio-platform.md        A plataforma DIO e suas Carreiras
│       ├── learning-experiences.md Experiências educacionais da DIO
│       └── security-basics.md     Fundamentos de segurança
├── evidence/
│   └── app_vulnerable.py     Cópia vulnerável para o laboratório
├── skills/
│   ├── README.md             Como criar uma skill
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── web-search/SKILL.md
│   └── vulnerability-analysis/
│       ├── SKILL.md          Guia da skill
│       └── README.md         Documentação da análise de vulnerabilidades
├── docs/
│   ├── glossary.md           Glossário de termos
│   ├── youcom-mcp.md         Como conectar a busca do You.com
│   ├── templates/
│   │   └── vulnerability-report.md Modelo de relatório técnico
│   └── reports/
│       └── sqli-login-report.md Relatório do laboratório SQL Injection
└── images/                   10 capturas de evidências do projeto
    ├── 01-sqli-login-bypass.png
    ├── 02-sqli-technical-report-1.png
    ├── 03-sqli-technical-report-2.png
    ├── 04-sqli-technical-report-3.png
    ├── 05-initial-appsec-analysis.png
    ├── 06-sql-parameterized-fix.png
    ├── 07-remediation-review.png
    ├── 08-sqli-regression-tests.png
    ├── 09-post-fix-appsec-analysis.png
    └── 10-authorization-and-scope.png
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

Este projeto foi desenvolvido como atividade prática do bootcamp Santander/DIO e é baseado no repositório original [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent). O DIO Agent acompanha estudantes nos Bootcamps e Formações da DIO; esta especialização acrescenta orientação defensiva de AppSec ao propósito educacional do agente.

Bons estudos, e vem com a gente. 🚀
