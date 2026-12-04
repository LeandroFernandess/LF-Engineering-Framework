# Contexto do LF Engineering System

Este projeto usa o LF Engineering System como uma biblioteca externa de
engenharia, somente leitura. A fonte oficial é o
[repositório LF Engineering Framework](https://github.com/LeandroFernandess/LF-Engineering-Framework).

## Fonte do Framework

Os documentos do projeto não armazenam a localização do Framework no
computador. Quando o repositório canônico estiver disponível no ambiente atual,
use-o para carregar as fontes de agentes, conhecimento, workflows, protocolos
e schemas listadas abaixo. Caso contrário, consulte o repositório oficial quando
estiver acessível e informe claramente quando uma fonte não puder ser acessada.

## Fontes canônicas

Consulte `knowledge/INDEX.md` antes de carregar conhecimento específico,
`knowledge/REGISTRY.md` antes de selecionar agentes ou handoffs e
`.ai/contracts.md` antes de criar ou validar artefatos.

Os diretórios canônicos do Framework são:

- `agents/`: responsabilidades e comportamento dos agentes.
- `knowledge/`: orientações reutilizáveis de engenharia.
- `workflows/`: workflows do ciclo de vida.
- `protocols/`: regras de handoff, tarefas, decisões e atualização de artefatos.
- `schemas/`: estruturas e expectativas de validação dos artefatos.

## Fronteira do projeto

- Trabalhe somente dentro do projeto cliente.
- Trate o LF Engineering System como somente leitura.
- Mantenha o estado específico do projeto em `.ai/` e os artefatos em `docs/`.
- Peça confirmação antes de operações destrutivas.
- Exija um plano aprovado antes de mudanças não triviais.

## Workflow

Use Engineering Manager e Orchestrator para classificar a demanda e selecionar
o workflow. Use agentes especializados quando necessário e encaminhe revisão,
QA/segurança, documentação e prontidão de entrega ao Tech Lead.
Orchestrator é um papel que o assistente ativo pode assumir quando não houver
orquestrador dedicado; isso não exige criar agentes nem instalar ferramentas.
Consulte `knowledge/REGISTRY.md` para o papel e seus limites.

Em projetos visuais, use o módulo de design/performance e o protocolo de
performance. Para superfícies web, valide mobile e desktop separadamente; para
superfícies visuais não web, registre evidências específicas conforme o protocolo.
Em projetos não visuais, registre a não aplicabilidade sem inventar métricas.

Quando houver movimento ou um simulador visual interativo orientado por modelo
explicitamente solicitado no escopo, use também
`knowledge/ENGINEERING_MOTION_DESIGN.md` para as orientações condicionais e a
revisão de QA aplicáveis. Para simuladores, use as seções existentes de PRD,
DESIGN e ARCHITECTURE para registrar fidelidade pretendida, fontes do modelo e
evidências de validação. O módulo não prescreve uma biblioteca nem adiciona uma
fase ao workflow.

Este contexto pode ser carregado por qualquer assistente ou CLI de IA. Adapters
específicos de fornecedor são opcionais e não substituem este documento.
