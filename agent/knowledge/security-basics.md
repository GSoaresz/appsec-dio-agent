# Fundamentos de segurança

Este material apresenta conceitos básicos para apoiar o aprendizado de segurança de aplicações (AppSec). Segurança envolve reduzir riscos de forma contínua, considerando pessoas, processos e tecnologia.

## Conceitos essenciais

- **Vulnerabilidade:** fraqueza em um sistema, componente, configuração ou processo que pode ser aproveitada ou causar dano.
- **Ameaça:** circunstância, evento ou agente capaz de causar dano a um ativo. Uma ameaça pode existir sem que uma vulnerabilidade específica tenha sido identificada.
- **Risco:** possibilidade de uma ameaça explorar uma vulnerabilidade e causar impacto. Sua avaliação considera probabilidade e consequências, além dos controles existentes.
- **Exposição:** grau em que um ativo, dado ou serviço está acessível ou sujeito a ameaças. Maior exposição pode aumentar oportunidades de ataque, mas não significa, por si só, que exista uma vulnerabilidade.

## Pilares CIA

A tríade CIA reúne três objetivos de segurança:

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos e só são alterados de maneira autorizada.
- **Disponibilidade:** sistemas e informações ficam acessíveis quando necessários a usuários autorizados.

Uma falha pode afetar um ou mais pilares. Por exemplo, acesso indevido pode comprometer confidencialidade; alteração não autorizada, integridade; e interrupção de serviço, disponibilidade.

## Princípios básicos

- **Defesa em profundidade:** use camadas de controles complementares, para que a falha de uma medida não deixe o ativo sem proteção.
- **Menor privilégio:** conceda a cada identidade apenas as permissões necessárias para sua tarefa, pelo menor tempo razoável.
- **Atualização contínua:** mantenha componentes e sistemas atualizados, acompanhando correções e avaliando mudanças com segurança.
- **Proteção desde o projeto:** considere segurança durante o desenvolvimento, e não apenas depois de um incidente.
- **Redução da superfície de ataque:** mantenha expostos somente serviços e recursos necessários.
- **Verificação e monitoramento:** revise controles e acompanhe sinais relevantes para detectar falhas e responder a mudanças.

Esses princípios orientam decisões, mas não garantem segurança absoluta. A aplicação depende do contexto e deve ser revista conforme os riscos mudam.
