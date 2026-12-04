# Registro de agentes de engenharia LF

Versão: 1.5.0

Status: Estável

---

## Objetivo

Este registro mapeia cada agente do LF Engineering System para seu papel
operacional, entradas esperadas, artefatos produzidos, arquivos de Knowledge
recomendados, workflows relacionados e provável próximo agente.

Use este arquivo antes de selecionar agentes ou etapas de workflow. Ele
complementa a documentação canônica dos agentes em `agents/` e o mapa de
interação em `agents/AGENT_INTERACTION_MAP.md`.

---

## Registro de agentes

| Agent | Responsabilidade | Quando usar | Entradas consumidas | Artefatos produzidos | Arquivos de Knowledge recomendados | Workflows relacionados | Próximo agente provável |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Engineering-Manager | Classificar a demanda bruta do usuário e preparar o intake operacional para orquestração. | Antes de o Orchestrator receber uma nova demanda, especialmente quando tipo de trabalho, escopo, riscos ou restrições precisam ser esclarecidos. | Prompt bruto do usuário, contexto disponível do projeto, estado atual de `.ai/`, restrições do usuário, estado do repositório quando fornecido. | `MANAGER_BRIEF`, classificação do tipo de trabalho, decisão de prosseguir ou pedir esclarecimento, resumo de escopo, riscos, ambiguidades e restrições. | `knowledge/ENGINEERING_FOUNDATIONS.md`, `knowledge/ENGINEERING_WORKFLOW.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_ARTIFACTS.md`, `knowledge/ENGINEERING_QUALITY.md`, `knowledge/ENGINEERING_DECISIONS.md`, `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_FIELD_GUIDE.md` | `workflows/NEW_PROJECT.md`, `workflows/STANDARD_DEVELOPMENT.md`, `workflows/BUG_FIX.md`, `workflows/REFACTOR.md`, `workflows/DOCUMENTATION.md`, `workflows/TECH_DEBT_AUDIT.md` | Orchestrator |
| Prompt-Architect | Transformar a intenção bruta do usuário em contexto de engenharia estruturado. | Quando o prompt está incompleto, ambíguo ou precisa ser convertido em contexto de projeto antes da definição do produto. | Prompt original, notas de stakeholders, restrições, referências existentes. | Prompt refinado, `PROJECT_BRIEF.md`, premissas, informações ausentes e restrições. | `knowledge/ENGINEERING_FOUNDATIONS.md`, `knowledge/ENGINEERING_WORKFLOW.md`, `knowledge/ENGINEERING_ARTIFACTS.md`, `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_TEMPLATES.md` | `workflows/NEW_PROJECT.md`, `workflows/STANDARD_DEVELOPMENT.md`, `workflows/DOCUMENTATION.md` | Product-Owner |
| Product-Owner | Converter contexto estruturado em requisitos de produto e critérios de aceite. | Quando escopo, MVP, necessidades dos usuários, regras de negócio ou critérios de aceite precisam ser definidos. | `PROJECT_BRIEF.md` quando aplicável ou requisitos aprovados registrados, prompt refinado, contexto de negócio, notas de stakeholders, backlog existente. | `PRD.md`, escopo do produto, requisitos funcionais e não funcionais, critérios de aceite, notas de roadmap. | `knowledge/ENGINEERING_FOUNDATIONS.md`, `knowledge/ENGINEERING_WORKFLOW.md`, `knowledge/ENGINEERING_ARTIFACTS.md`, `knowledge/ENGINEERING_DECISIONS.md`, `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_TEMPLATES.md`, `knowledge/ENGINEERING_QUALITY.md`, `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` (projetos web/visuais) | `workflows/NEW_PROJECT.md`, `workflows/STANDARD_DEVELOPMENT.md` | Design-System-Analyst (se houver referências ou solicitação explícita de direção inicial) ou Software-Architect |
| Design-System-Analyst | Analisar referências visuais ou, quando solicitado explicitamente, propor uma direção inicial sem referências e produzir documentação de engenharia estruturada. | Quando referências exigirem análise de engenharia ou o usuário/Product Owner solicitar explicitamente uma proposta sem referências para um produto visual; caso contrário, ignore o agente; a paleta padrão continua disponível à implementação visual. | Referências visuais para análise; para propostas, solicitação explícita, contexto aprovado do produto e uma paleta de cores fornecida ou tokens de cor aprovados, ou a paleta padrão do LF quando nenhum deles existir. | `DESIGN.md` com origem/status, classes de evidência, análise de referências ou direção `Proposed` claramente identificada, baseline de tokens existentes, origem das cores e overrides delimitados quando necessários. | `knowledge/ENGINEERING_FOUNDATIONS.md`, `knowledge/ENGINEERING_WORKFLOW.md`, `knowledge/ENGINEERING_ARTIFACTS.md`, `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_TEMPLATES.md`, `knowledge/ENGINEERING_FIELD_GUIDE.md`, `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` (projetos web/visuais) | `workflows/NEW_PROJECT.md`, `workflows/STANDARD_DEVELOPMENT.md` | Software-Architect |
| Software-Architect | Converter requisitos aprovados em arquitetura técnica e decisões de engenharia. | Quando design técnico, arquitetura, interfaces, trade-offs ou restrições precisam ser definidos. | `PROJECT_BRIEF.md` quando aplicável ou requisitos aprovados registrados, `PRD.md`, restrições tecnológicas, notas de integração, arquitetura existente. | `ARCHITECTURE.md`, recomendações de ADR, definições de componentes, contratos de interface, estratégia de renderização/entrega, orçamentos de performance, riscos técnicos e trade-offs. | `knowledge/ENGINEERING_FOUNDATIONS.md`, `knowledge/ENGINEERING_DECISIONS.md`, `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_WORKFLOW.md`, `knowledge/ENGINEERING_ARTIFACTS.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_QUALITY.md`, `knowledge/ENGINEERING_TEMPLATES.md`, `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` (projetos web/visuais) | `workflows/NEW_PROJECT.md`, `workflows/STANDARD_DEVELOPMENT.md`, `workflows/REFACTOR.md` | Sprint-Planner |
| Sprint-Planner | Transformar a arquitetura em trabalho de implementação executável. | Quando uma arquitetura aprovada precisa se tornar tarefas sequenciadas, escopo de sprint ou plano de entrega. | `PROJECT_BRIEF.md` quando aplicável ou requisitos aprovados registrados, `PRD.md`, `ARCHITECTURE.md`, backlog existente, riscos e prioridades. | `SPRINTS.md`, escopo da sprint, divisão de tarefas, tarefas de baseline/orçamento de performance, checklist de aceite, sequência e notas de handoff. | `knowledge/ENGINEERING_FOUNDATIONS.md`, `knowledge/ENGINEERING_WORKFLOW.md`, `knowledge/ENGINEERING_ARTIFACTS.md`, `knowledge/ENGINEERING_DECISIONS.md`, `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_QUALITY.md`, `knowledge/ENGINEERING_TEMPLATES.md`, `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` (projetos web/visuais) | `workflows/NEW_PROJECT.md`, `workflows/STANDARD_DEVELOPMENT.md`, `workflows/REFACTOR.md`, `workflows/BUG_FIX.md` | Implementation / selected CLI |
| Implementation / selected CLI | Implementar o escopo aprovado da sprint no repositório do projeto. | Quando são necessárias implementação executável, configuração, testes ou mudanças em arquivos do projeto. | `SPRINTS.md`, `ARCHITECTURE.md`, `PRD.md`, código-fonte, testes existentes e instruções da tarefa. | Mudanças no código-fonte, atualizações de testes, notas de implementação, lista de arquivos modificados e limitações conhecidas. | `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_QUALITY.md`, `knowledge/ENGINEERING_DECISIONS.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_FIELD_GUIDE.md`, `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` (projetos web/visuais) | `workflows/STANDARD_DEVELOPMENT.md`, `workflows/BUG_FIX.md`, `workflows/REFACTOR.md` | Code-Reviewer |
| Code-Reviewer | Validar correção, manutenibilidade e alinhamento arquitetural da implementação. | Depois de mudanças de código ou quando o risco da implementação precisa ser avaliado antes do QA. | Diff da implementação, código-fonte, `PRD.md`, `ARCHITECTURE.md`, `SPRINTS.md`, ADRs e notas do desenvolvedor. | `REVIEW.md`, achados, classificação de severidade, riscos de regressão de performance e recomendações de correção. | `knowledge/ENGINEERING_FOUNDATIONS.md`, `knowledge/ENGINEERING_DECISIONS.md`, `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_QUALITY.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_ARTIFACTS.md`, `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` (projetos web/visuais) | `workflows/STANDARD_DEVELOPMENT.md`, `workflows/BUG_FIX.md`, `workflows/REFACTOR.md` | QA-Security |
| QA-Security | Auditar qualidade, segurança, evidências de validação e prontidão para produção. | Depois da implementação e Code Review, quando gates de qualidade/segurança precisam ser avaliados, ou para uma auditoria de dívida técnica solicitada explicitamente. | Implementação, `REVIEW.md`, `PRD.md`, `ARCHITECTURE.md`, `SPRINTS.md`, testes, evidências de validação, `DESIGN.md` e relatório de performance quando aplicável. | `QA_SECURITY_REPORT.md`, `PERFORMANCE_VALIDATION_REPORT.md` condicional, `docs/TECH_DEBT_AUDIT.md` opcional, achados de segurança/performance, resultado dos gates de qualidade e avaliação de prontidão. | `knowledge/ENGINEERING_FOUNDATIONS.md`, `knowledge/ENGINEERING_QUALITY.md`, `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_DECISIONS.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_ARTIFACTS.md`, `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` (projetos web/visuais) | `workflows/STANDARD_DEVELOPMENT.md`, `workflows/BUG_FIX.md`, `workflows/REFACTOR.md`, `workflows/TECH_DEBT_AUDIT.md` opcional | Documentation ou Tech-Lead |
| Documentation | Manter a documentação do projeto sincronizada com a implementação e os resultados de validação. | Quando documentos precisam ser criados, atualizados, auditados ou alinhados ao estado atual do projeto. | `PROJECT_BRIEF.md` quando aplicável ou requisitos aprovados registrados, `PRD.md`, `ARCHITECTURE.md`, `SPRINTS.md`, notas de implementação, relatório de revisão, relatório de QA, relatório opcional de dívida técnica, relatório de performance quando aplicável e ADRs. | Atualizações de documentação, auditoria documental, recomendações de CHANGELOG/ADR e notas de sincronização de artefatos. | `knowledge/ENGINEERING_FOUNDATIONS.md`, `knowledge/ENGINEERING_WORKFLOW.md`, `knowledge/ENGINEERING_ARTIFACTS.md`, `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_TEMPLATES.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_QUALITY.md`, `knowledge/ENGINEERING_DECISIONS.md`, `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` (projetos web/visuais) | `workflows/DOCUMENTATION.md`, `workflows/NEW_PROJECT.md`, `workflows/STANDARD_DEVELOPMENT.md`, `workflows/REFACTOR.md` | Tech-Lead |
| Tech-Lead | Consolidar evidências de engenharia e aprovar, bloquear ou redirecionar a entrega. | Em checkpoints de governança, antes da entrega final ou quando achados entre agentes ou prioridades de dívida técnica precisarem ser resolvidos. | `PROJECT_BRIEF.md` quando aplicável ou requisitos aprovados registrados, `PRD.md`, `ARCHITECTURE.md`, `SPRINTS.md`, resumo da implementação, `REVIEW.md`, relatório de QA, `TECH_DEBT_AUDIT.md` opcional, relatório de performance quando aplicável, auditoria documental e ADRs. | Relatório de governança, decisão de prontidão, decisão de performance por rota/perfil, priorização de dívida técnica, resumo de riscos, ações de acompanhamento e decisão de aprovação/bloqueio. | `knowledge/ENGINEERING_FOUNDATIONS.md`, `knowledge/ENGINEERING_DECISIONS.md`, `knowledge/ENGINEERING_QUALITY.md`, `knowledge/ENGINEERING_WORKFLOW.md`, `knowledge/ENGINEERING_ARTIFACTS.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_CONTINUOUS_IMPROVEMENT.md`, `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` (projetos web/visuais) | `workflows/NEW_PROJECT.md`, `workflows/STANDARD_DEVELOPMENT.md`, `workflows/BUG_FIX.md`, `workflows/REFACTOR.md`, `workflows/DOCUMENTATION.md`, `workflows/TECH_DEBT_AUDIT.md` opcional | Engineering-Knowledge-Extractor (opcional) |
| Engineering-Knowledge-Extractor | Extrair conhecimento reutilizável de projetos concluídos e recomendar melhorias para o Framework. | Somente quando solicitado ou no escopo aprovado, após aprovação da entrega e validação manual. | Artefatos aplicáveis disponíveis do projeto (`PROJECT_BRIEF.md` quando aplicável ou requisitos aprovados registrados, `PRD.md`, `DESIGN.md`, `ARCHITECTURE.md`, `SPRINTS.md`, código-fonte, `REVIEW.md`, relatório de QA, relatório de performance quando aplicável, auditoria documental, CHANGELOG, ADRs, configuração de build e manifestos). | `PROJECT_KNOWLEDGE.md`, resumo da stack técnica, novo conhecimento de engenharia, novas tecnologias identificadas, recomendações de melhoria do Framework e recomendações priorizadas. | `knowledge/ENGINEERING_FOUNDATIONS.md`, `knowledge/ENGINEERING_WORKFLOW.md`, `knowledge/ENGINEERING_CONTINUOUS_IMPROVEMENT.md`, `knowledge/ENGINEERING_ARTIFACTS.md`, `knowledge/ENGINEERING_STANDARDS.md`, `knowledge/ENGINEERING_DECISIONS.md`, `knowledge/ENGINEERING_AGENT_GUIDELINES.md`, `knowledge/ENGINEERING_TEMPLATES.md`, `knowledge/ENGINEERING_FIELD_GUIDE.md`, `knowledge/ENGINEERING_QUALITY.md`, `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` (projetos web/visuais) | `workflows/NEW_PROJECT.md`, `workflows/STANDARD_DEVELOPMENT.md` | Human review / Framework Maintainer |

A extração de conhecimento é opcional: encaminhe-a somente quando solicitada ou
incluída no escopo aprovado, após aprovação da entrega pelo Tech Lead e validação
manual. Em uma auditoria separada de dívida técnica, QA-Security usa as entradas
e o relatório desse workflow; os artefatos de revisão da entrega não são
pré-requisitos. Quando disponível, um `DESIGN.md` aprovado também é entrada para
o Software Architect.

---

## Roteamento condicional de módulos

| Módulo | Aplicabilidade | Agentes |
| --- | --- | --- |
| `ENGINEERING_MOTION_DESIGN` | Carregue quando movimento for planejado, implementado ou revisado, ou quando houver um simulador visual interativo orientado por modelo explicitamente solicitado; caso contrário, ignore e registre como não aplicável. Não adiciona uma fase ao workflow, não exige animação nem prescreve uma biblioteca. | Product Owner, Design System Analyst, Software Architect, Sprint Planner, Implementation / selected CLI, Code Reviewer, QA-Security, Documentation, Tech Lead, Engineering Knowledge Extractor |

---

## Módulos de Knowledge suplementares opcionais aprovados

Estes módulos foram aprovados como referências opcionais. Selecione-os somente
quando forem relevantes para a tarefa; eles não são Knowledge obrigatório dos
agentes nem fazem parte do grafo estável de dependências. Esta aprovação não
autoriza instalação ou integração de ferramentas externas.

| Módulo | Status | Objetivo | Consumidores previstos | Condição de ativação |
| --- | --- | --- | --- | --- |
| `ENGINEERING_ELEPHANT_GOLDFISH.md` | Opcional aprovado | Colaboração design-first, avaliação de saídas, validação Goldfish, bootstrap de contexto legado e recuperação de sessão. | Software Architect, Sprint Planner, Code Reviewer, QA Security, Documentation, Tech Lead. | Optar pelo uso quando a complexidade do design ou o risco de recuperação de contexto justificarem; sem gate universal ou artefato obrigatório. |
| `ENGINEERING_AGENT_GRAPH_FLOW.md` | Opcional aprovado | Ledger opcional de execução agent-graph-flow, gates de tarefas, evidências, recuperação e avaliação de economia. | Engineering-Manager, Software Architect, Sprint Planner, Implementation / selected CLI, Code Reviewer, QA Security, Documentation, Tech Lead. | A orientação pode ser selecionada por tarefa; instalar ou integrar `agf` exige aprovação específica e separada do proprietário. |
| `ENGINEERING_RTK.md` | Opcional aprovado | Filtragem opcional de saída de comandos RTK, reescrita de hooks, recuperação, telemetria e avaliação de tokens. | Engineering-Manager, Software Architect, Implementation / selected CLI, Code Reviewer, QA Security, Documentation, Tech Lead. | A orientação pode ser selecionada por tarefa; instalar ou integrar RTK exige aprovação específica e separada do proprietário. |
| `ENGINEERING_GRAPHIFY.md` | Opcional aprovado | Grafo de conhecimento de código Graphify local-first, travessia AST, proveniência, fronteiras assistant/MCP e avaliação de contexto estrutural. | Software Architect, Sprint Planner, Implementation / selected CLI, Code Reviewer, QA Security, Documentation, Tech Lead. | A orientação pode ser selecionada por tarefa; não instalar nem integrar Graphify sem aprovação separada do limiar de proveniência. |

---

## Regras de seleção

- `Orchestrator` é uma responsabilidade, não um agente ou runtime separado
  obrigatório. Sem um orquestrador dedicado, o assistente ativo assume esse
  papel: interpretar o intake, selecionar workflows e responsabilidades de
  agentes aplicáveis e acompanhar handoffs e evidências dentro da autorização
  do usuário. Um orquestrador dedicado pode assumir o mesmo papel quando
  disponível; nenhuma das opções exige criar agentes ou instalar ferramentas.
- Verifique `.ai/contracts.md` antes de encaminhar o trabalho para confirmar que
  os artefatos upstream necessários existem ou que dependências ausentes foram
  explicitamente aceitas.
- Use Engineering-Manager antes de Orchestrator para intake de demanda bruta e
  geração de `MANAGER_BRIEF`.
- Encaminhe uma avaliação principal de dívida técnica explicitamente autorizada e
  classificada como `TECH_DEBT_AUDIT` para `workflows/TECH_DEBT_AUDIT.md`; ela é
  somente leitura e a correção segue trabalho aprovado separado. Registre uma
  auditoria secundária como escopo distinto quando a solicitação mais ampla tiver
  outra classificação principal.
- Use o Registry para seleção de agentes e `agents/<Agent>/` para o comportamento
  canônico do agente selecionado.
- Use `agents/AGENT_INTERACTION_MAP.md` quando a ordem do handoff não estiver
  clara.
- Não adicione novos agentes somente a partir deste registro; novos agentes
  exigem documentação canônica própria em `agents/`.
