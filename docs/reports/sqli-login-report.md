# Relatório técnico de vulnerabilidade: SQL Injection no login

## Identificação do achado

- **Título:** SQL Injection com contorno de autenticação no login SQLite
- **ID do achado:** Não atribuído
- **Data da análise:** Não informada nas evidências disponíveis
- **Analista:** Não identificado
- **Status:** Mitigado em `app.py`; a cópia vulnerável é preservada em `evidence/app_vulnerable.py` para referência do laboratório.

## Ativo e escopo

- **Ativo(s) avaliado(s):** fluxo de login SQLite em `app.py` e cópia vulnerável `evidence/app_vulnerable.py`.
- **Ambiente:** laboratório local, conforme contexto fornecido anteriormente pelo solicitante; próprio, autorizado e isolado segundo esse relato.
- **Dentro do escopo:** revisão estática dos dois arquivos e consideração dos seis resultados de teste relacionados pelo solicitante.
- **Fora do escopo e limites:** não houve execução independente de testes nesta etapa; não foram avaliados outros ativos, código, configurações ou exposição de rede.
- **Autorização:** o solicitante descreveu anteriormente o laboratório como próprio, autorizado e isolado. A documentação formal dessa autorização não foi verificada neste relatório.

## Descrição técnica

Na versão vulnerável, `evidence/app_vulnerable.py:33–37`, o login constrói a consulta SQL interpolando diretamente os valores de `username` e `password`; em particular, a interpolação aparece na linha 35. Entradas controladas pelo usuário podem, portanto, alterar a lógica da instrução SQL. O teste informado em que o payload `' OR '1'='1' --` foi aceito é compatível com contorno da condição de autenticação.

Na versão corrigida, `app.py:32–36`, a consulta usa placeholders `?` e passa `(username, password)` como parâmetros separados para `connection.execute()`. O driver trata esses dados como valores, em vez de interpretá-los como parte da sintaxe SQL.

## Evidências observadas

| Categoria | Evidência ou informação | Fonte/método | Limitações |
|---|---|---|---|
| Fato verificado pelo analista | `evidence/app_vulnerable.py` interpola os campos de login diretamente na consulta SQL. | Revisão estática do arquivo; linhas 33–37. | Não executei a versão vulnerável nesta etapa. |
| Fato verificado pelo analista | `app.py` usa placeholders `?` e fornece os valores separadamente em uma tupla a `connection.execute()`. | Revisão estática do arquivo; linhas 32–36. | Revisão estática não substitui testes dinâmicos ou análise de outros caminhos. |
| Informação fornecida pelo solicitante | Na versão vulnerável, usuário inexistente foi recusado e credenciais fictícias válidas foram aceitas. | Resultados de teste informados pelo solicitante. | Não reproduzidos independentemente nesta etapa. |
| Informação fornecida pelo solicitante | Na versão vulnerável, o payload `' OR '1'='1' --` foi aceito. | Resultado de teste informado pelo solicitante. | Não recebi logs, captura de tela ou saída bruta; o resultado é registrado como relato, não como observação direta minha. |
| Informação fornecida pelo solicitante | Na versão corrigida, credenciais válidas continuaram funcionando, senha incorreta foi recusada e o mesmo payload foi recusado. | Resultados de teste informados pelo solicitante. | Não reproduzidos independentemente nesta etapa. |
| Hipótese ou risco potencial | Se uma versão vulnerável recebesse entradas de um usuário não confiável e tivesse acesso a dados reais, o contorno de autenticação poderia permitir acesso não autorizado ao que o fluxo de login disponibiliza. | Inferência condicional a partir da falha e do contexto de dados/permissões. | Não foi demonstrado acesso a dados reais, leitura adicional, alteração ou impacto em disponibilidade. |

## Impacto (CIA)

- **Confidencialidade:** o contorno de autenticação foi relatado no laboratório. Acesso a dados além da aceitação do login não foi demonstrado; em outro sistema, exposição dependeria dos dados e permissões disponíveis após autenticação.
- **Integridade:** não houve evidência de alteração de dados. Impacto em integridade permanece potencial e depende de outras operações e permissões não avaliadas.
- **Disponibilidade:** não houve evidência de indisponibilidade, exclusão de dados ou interrupção. Esse impacto não foi testado.

## Probabilidade de exploração

- **Avaliação:** Alta na condição específica testada contra a versão vulnerável, caso a entrada de usuário seja controlável; a exposição permanece limitada pelo contexto local descrito.
- **Justificativa:** o solicitante informou que o payload de teste contornou o login vulnerável. Isso evidencia viabilidade naquele fluxo, mas não estabelece exploração remota, exposição pública ou probabilidade em outro ambiente.

## Severidade

- **Classificação:** Média para o laboratório avaliado.
- **Justificativa:** o comportamento relatado demonstra contorno de autenticação na versão vulnerável, um impacto relevante. A severidade é contextualizada pelo ambiente local e isolado, uso de credenciais fictícias e ausência de evidência de acesso a dados reais, alteração ou interrupção. Um sistema real com exposição e dados relevantes poderia ter impacto maior; esse cenário não foi avaliado.
- **Pontuação:** Não calculada; não há base contextual suficiente para uma pontuação numérica.

## Classificações

- **CWE:** CWE-89 — Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection'). A classificação corresponde à interpolação direta dos campos de login na consulta da versão vulnerável.
- **OWASP:** OWASP Top 10 2021 — A03: Injection. A consulta vulnerável incorpora entrada não confiável à instrução SQL.
- **MITRE ATT&CK:** Não aplicável diretamente com as evidências disponíveis. SQL Injection identifica a fraqueza e o método de exploração, mas não é automaticamente uma técnica ATT&CK. O laboratório não demonstra aplicação pública, atividade adversária ou comportamento pós-exploração necessário para justificar um mapeamento a uma técnica específica.

## Recomendações de correção

1. **Correção da causa:** manter em `app.py` a consulta SQL com placeholders `?` e os valores de `username` e `password` vinculados separadamente como tupla em `connection.execute()`. A parametrização impede que os valores sejam interpretados como sintaxe SQL.
2. **Redução de exposição ou mitigação complementar:** manter o laboratório isolado e usar apenas dados fictícios. Não há evidência suficiente para recomendar controles adicionais específicos de implantação.
3. **Prioridade e dependências:** preservar a parametrização em todas as consultas que recebam valores externos; a revisão aqui se limita aos dois arquivos indicados.

## Plano de validação e resultados após a correção

- **Plano:** verificar o comportamento de credenciais válidas, senha incorreta e o payload usado contra a versão vulnerável; confirmar que a autenticação normal continua funcional e que a entrada maliciosa não contorna o login.
- **Ambiente e escopo:** laboratório local informado pelo solicitante; fluxos de login dos arquivos analisados.
- **Resultados:** conforme informado pelo solicitante, credenciais válidas continuaram funcionando na versão corrigida, senha incorreta foi recusada e o payload de SQL Injection foi recusado. Esses resultados não foram executados nem reproduzidos por mim nesta etapa.
- **Limitações:** os resultados foram fornecidos pelo solicitante; não foram disponibilizados logs ou saídas brutas e nenhum teste independente foi realizado ao elaborar este relatório.

## Limitações da análise e riscos residuais

- **Limitações:** análise restrita a `app.py` e `evidence/app_vulnerable.py`, além dos resultados de teste relatados. Não inclui execução própria, análise de implantação, rede, permissões do sistema ou outras consultas/componentes.
- **Riscos residuais:** esta conclusão não prova ausência de SQL Injection em componentes não analisados. `evidence/app_vulnerable.py` permanece intencionalmente vulnerável como cópia de referência e não deve ser tratada como implementação corrigida. Não foram avaliados outros riscos de autenticação ou armazenamento.

## Parecer final

**Parecer:** Mitigada.

A causa da SQL Injection foi removida do fluxo de login em `app.py` por parametrização, conforme revisão estática do código; os resultados de regressão e recusa do payload são informados pelo solicitante, não reproduzidos nesta análise. O parecer aplica-se somente ao código corrigido e ao escopo analisado. `evidence/app_vulnerable.py` preserva intencionalmente a versão vulnerável para o laboratório e continua vulnerável.