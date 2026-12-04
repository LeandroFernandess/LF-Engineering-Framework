# Registro de alterações

Idiomas: [EN-US](../../../CHANGELOG.md) | [PT-BR](CHANGELOG.md)

Idioma-fonte: EN-US<br>
Versão da fonte: `v1.6.0` mais mudanças não lançadas<br>
Baseline publicada: `v1.6.0`; `v1.5.0` foi a primeira release pública<br>
Fonte: `CHANGELOG.md`

Todas as mudanças relevantes no **LF Engineering Framework** são registradas neste arquivo.

Este projeto segue uma estratégia de versionamento estruturada, na qual cada release representa uma evolução significativa da metodologia de engenharia.

As versões anteriores a `v1.5.0` abaixo são registros históricos do repositório
privado predecessor. Seu histórico Git, branches, tags e artefatos de release não
foram migrados para este repositório público limpo. O PDF de segurança versionado foi gerado em uma execução de teste e não é
evidência de auditoria; referências abaixo a avaliações anteriores são históricas.

# Não lançado

## Adicionado

* Definidas evidências de performance web e não web e integrada a inspeção contextual de segurança à skill de revisão de segurança.



* Adicionadas uma explicação em português e uma ilustração SVG interativa de agentes, LLMs, RAG, MCP e skills, com cenário fictício de suporte.

* Adicionado um mapa conciso de navegação do Framework para agentes.

* Adicionada a skill bilíngue `lf-diagram-design` para diagramas corretos e acessíveis, com revisão do resultado renderizado.

* Adicionada a skill bilíngue `lf-system-design-learning` para lições e explicações visuais de system design acessíveis e baseadas em evidências.

* Adicionada a skill de projeto bilíngue `lf-web-performance` para diagnóstico e melhoria de desempenho web com evidências em mobile e desktop.

## Alterado

* Documentadas a compatibilidade dos rótulos SVG e a alternativa da fonte do mapa do Framework.

* Corrigidos os testes de fronteira do bootstrap para selecionar adapter válido e verificar o motivo esperado da recusa.

* Corrigida a data do PDF de segurança preservado e distinguida da auditoria anterior citada nos registros históricos.

* Esclarecido que o inspetor preliminar de segurança sobrescreve o PDF de saída escolhido e preserva os arquivos inspecionados.

* Gerados os pacotes de instalação a partir do archive da release commitada, impedindo a inclusão de arquivos locais ignorados.

* Esclarecidas no índice dos ADRs as decisões substituídas sobre adapter e empacotamento e corrigida a referência de empacotamento.

* Identificado o ADR-011 como substituído pelo ADR-023 nos índices e registros das decisões.

* Identificadas a baseline da análise de lacunas Elephant-Goldfish e a referência aos resultados do piloto posterior.

* Identificadas as observações de ambiente e workspace do RTK como históricas.

* Identificados o workspace e o estado de tarefa da avaliação AGF como observações históricas.

* Esclarecidas a medição por origem e a situação da integração nas referências históricas de performance.

* Esclarecida a superfície de consulta opcional do Graphify e removido um exemplo vazio.


* Corrigido o exemplo de TBT/INP e esclarecido o handoff opcional de extração de conhecimento nas orientações de design/performance.

* Esclarecidos o registro histórico v1.3.0 no roadmap e o escopo da descrição de nove skills do bootstrap deste checkout.

* Esclarecido que a sequência no índice de Knowledge orienta a leitura e não impõe dependências entre módulos adjacentes.

* Esclarecidas no registro de agentes a extração opcional de conhecimento e as entradas da auditoria de dívida técnica separada.

* Esclarecido que templates não inventam fatos do projeto e que os requisitos aplicáveis dos schemas continuam vigentes.

* Esclarecidas a fronteira dos projetos clientes e a autorização de publicação nas orientações de melhoria contínua.

* Esclarecidas as etapas condicionais do ciclo, a documentação de design visual e a autorização para publicar release ou tag.

* Esclarecidos no overview o idioma padrão do bootstrap e a origem da release v1.3.0 no repositório predecessor.

* Completada a tabela de responsabilidades do mapa de agentes para intake e proposta condicional de design.

* Corrigida a baseline publicada do módulo de motion design no índice de idiomas.

* Corrigida a localização do contrato do cliente e distinguido o inventário atual de skills da release v1.6.0 no guia de configuração.

* Esclarecido que o comando estático do instalador Windows é um bloco de execução alternativo.

* Alinhada às instruções do projeto a orientação condicional da skill LF Design para simuladores.

* Corrigida a condição de aplicabilidade do schema de design em português e alinhados os nomes de status de tarefas ao schema.

* Alinhada a matriz de aplicabilidade de qualidade à classificação de lacuna de controle do QA-Security.

* Alinhada a regra de prioridades do módulo de Decisões aos Fundamentos e completada sua lista de consumidores.

* Completada a lista de consumidores de Fundamentos e esclarecida a fronteira entre orientações do Framework e registros do projeto.

* Alinhadas as orientações de consumo de Knowledge e saída dos agentes e corrigida a versão no rodapé das diretrizes de agentes.

* Corrigido o mapa do diretório de Knowledge e esclarecida a relação das orientações e versões dos módulos com o Framework.

* Alinhado o índice de agentes à coleção canônica do Framework e esclarecidos a rastreabilidade e o reaproveitamento de orientações.

* Esclarecido o estado inicial do artefato de design condicional e restaurada, em português, a justificativa de sua dependência arquitetural.

* Esclarecidos o escopo da revisão do Tech Lead, a entrada de QA e as evidências condicionais de movimento/modelo.

* Esclarecida a documentação de comportamento planejado e alinhadas as orientações de ADR ao schema canônico.

* Esclarecidos o relatório de QA da entrega e sua distinção de uma auditoria separada de dívida técnica.

* Esclarecidos o handoff e a entrada condicional de design do Code Reviewer e corrigida a tradução de feedback do usuário.

* Alinhadas a saída e a orientação de schema do Sprint Planner ao checkpoint de aprovação da implementação.

* Alinhadas as orientações do Software Architect ao schema de arquitetura e à entrada aplicável de design aprovado.

* Alinhados as orientações e o schema do Knowledge Extractor à execução opcional após a entrega, às evidências disponíveis e aos resultados sem achados.

* Alinhadas as orientações do Design System Analyst ao schema de design e à sequência opcional de extração após a entrega.

* Alinhadas as orientações do Product Owner para PRD e sequenciamento provisório de entregas aos contratos de artefatos e ao Sprint Planner.

* Esclarecido o tratamento de requisitos críticos ausentes e ambiguidades não resolvidas pelo Prompt Architect.

* Alinhado o escalonamento de efeitos de alto risco do Engineering Manager à sua regra de autorização.

* Adicionadas as verificações documentais e os testes de regressão dos instaladores às instruções de contribuição e ao checklist de pull request, alinhados ao CI.

* Alinhado o estado inicial de agentes ao Engineering Manager e completadas as estruturas iniciais de PRD, arquitetura e sprints conforme seus schemas canônicos.

* Esclarecidas a responsabilidade de orquestração, a extração opcional pós-entrega, as entradas rastreáveis do PRD e a classificação da auditoria de dívida técnica somente leitura. Alinhados Knowledge condicional dos agentes, registro de artefatos gerados, sequência ilustrativa de sprints e proveniência histórica.

* Esclarecidas as orientações sobre release publicada e checkout, a autoridade do Knowledge, o histórico do roadmap, o status de tradução e a navegação dos pacotes. Os pacotes EN-US apontam para a versão correspondente do changelog e do ADR em PT-BR.

* Incluídos o mapa do Framework e guias visuais nos pacotes de instalação e adicionada uma explicação de agentes em inglês; os guias interativos permanecem em português.

* Redesenhada a explicação de agentes e adicionado um mapa visual interativo do Framework, com cenas SVG progressivas, repetição de etapa e controles de reprodução.

* Ampliadas as orientações bilíngues de movimento e desempenho web sobre cenas pesadas, alternativas, recuperação e continuidade a partir de uma análise delimitada de portfólio.

* Ampliadas as orientações bilíngues de design e a `lf-design` com revisão contextual de navegação, rodapé, CTA, estilos de referência e movimento na rolagem.

* Organizadas as pesquisas sobre PageSpeed e Designed to Scale como referências datadas e não normativas vinculadas às suas avaliações.

* Atualizadas as orientações da release publicada e ignorados artefatos locais de desenvolvimento na raiz do Framework.

# Versão 1.6.0

## Adicionado

* Adicionada `lf-security-review` bilíngue para revisões de segurança delimitadas e baseadas em evidências.

* Adicionados o roteamento bilíngue `lf-design` e orientações seletivas de interação inspiradas em Emil Kowalski.

* Adicionada a paleta padrão de 32 cores do LF como fallback para projetos visuais sem paleta especificada ou tokens de cor já aprovados, com mapeamento semântico acessível e arquivos de referência nos seis pacotes de instalação.

* Assistente local bilíngue (`setup.sh`/`setup.ps1`), prévia, confirmação e animação opcional sem dependências adicionais.
* Adicionados um cabeçalho estático com o contato do responsável e um indicador de atividade do bootstrap em uma linha.
* Validação anterior à escrita, prévia PT-BR sem duplicações e testes de regressão da instalação guiada.
* Fonte EN-US corrigida nas onze especificações de agentes, glossário bilíngue e registros com escopo de revisão semântica dos 143 pares EN-US/PT-BR ativos; validação ampliada de documentos públicos e links.
* Adicionado o guia bilíngue `GET_STARTED`, com comandos exatos para macOS/Linux/Windows e alternativa por checkout enquanto os pacotes por plataforma não estiverem disponíveis.
* Adicionados seis pacotes de instalação versionados por sistema/idioma, com validação de checksum e manifesto e destinos separados para Framework e projeto, sem sobrescrita.
* Reorganizadas as primeiras perguntas para selecionar sistema operacional e idioma em inglês.
* Adicionados menus verticais, destaque imediato das escolhas, navegação de uma etapa com `b` e prévia compacta alinhada com totais de inclusão e preservação.

* Adicionadas orientações opcionais e independentes de tecnologia para
  simuladores visuais interativos orientados por modelo, incluindo proveniência
  do modelo, estado compartilhado, revisão numérica, controle do usuário e
  evidências visuais.
* Adicionado um modelo opcional e copiável de primeiro prompt para iniciar
  projetos, com limites explícitos de aprovação e sugestões de MCP do criador não
  obrigatórias.
* Adicionadas cópias localizadas de `START_PROJECTS.md` e
  `FIRST_PROMPT_TEMPLATE.md` aos projetos, com links ao repositório oficial do
  Framework fixados na versão instalada quando disponível.
* Adicionadas quatro skills bilíngues curtas, mantidas pelo Framework, para
  integração inicial, planejamento, implementação aprovada e revisão de entrega.
  O bootstrap as instala em `.claude/skills/` para Claude e `.agents/skills/`
  para Codex, Gemini e OpenCode; cada pacote de idioma inclui somente suas skills.

## Alterado

* Tornada obrigatória a escolha explícita entre Codex, Claude, Gemini ou OpenCode nos bootstraps interativo e direto; removida a seleção implícita de adapter.
* Adicionados divisores aos templates de PRD e às etapas, à revisão e aos resumos da instalação guiada.
* Substituído o conteúdo duplicado do README do Product Owner por uma página inicial concisa, preservando o requisito específico de performance móvel/desktop.
* Ampliadas as orientações condicionais existentes de motion design e o workflow
  do projeto sem adicionar agente, fase de workflow, dependência externa ou meta
  fixa de performance.
* Removidas a árvore `.opencode/` duplicada na raiz do Framework e a configuração
  MCP independente. O OpenCode continua disponível como adapter opcional
  compartilhado, apontando para agentes e workflows canônicos do Framework.
* Removidas dos documentos e registros instalados as localizações do Framework
  específicas de cada computador. O registro identifica a fonte pública e sua
  versão; o OpenCode usa uma referência remota do repositório fixada na versão, sem caminho de
  instalação local.
* Mantido o bootstrap nativo não interativo e adicionados assets ao fluxo de release, sem publicar uma nova tag nesta alteração.

---

# Versão 1.5.0

Status da release

Estável; primeira release pública, publicada em 2026-11-03 após validação multiplataforma

Tipo de release

Snapshot público limpo e distribuição neutra do Framework

## Adicionado

* Publicado o primeiro snapshot público limpo em
  `LeandroFernandess/LF-Engineering-Framework`. Nenhum commit, branch ou tag do
  repositório privado predecessor foi importado; `v1.4.0` permanece histórica e
  não é uma tag deste repositório.
* Adicionado um inspetor de segurança local, somente leitura e preliminar, com
  redação e testes de regressão para links simbólicos; ele não substitui a
  revisão QA-Security.
* Habilitado GitHub Private Vulnerability Reporting e incluído um e-mail público
  autorizado na política de segurança.

## Alterado

* Adicionado `/.ai/state/` ao `.gitignore` de projetos gerados para manter o
  estado de coordenação local por padrão. Arquivos `.gitignore` de projetos
  existentes continuam preservados e exigem adoção manual da regra.
* Renomeados os arquivos de release para `lf-engineering-framework-v<VERSION>`,
  alinhando-os ao repositório público e ao nome do Framework.
* Atualizados os comandos de clone, os metadados de publicação e os baselines de
  release EN-US/PT-BR para o repositório público.

## Corrigido

* Adicionado checkout da tag validada no job de publicação com privilégio
  mínimo antes de `gh release create --verify-tag`, além de conferir se o commit
  local corresponde ao commit testado. Isso corrige a falha de publicação sem
  repositório Git e preserva a verificação da tag remota e o gatilho exclusivo
  por tag.
* O bootstrap passou a recusar gravações por diretórios-pai vinculados no
  projeto-alvo, impedindo a criação de arquivos de template fora do destino
  selecionado; foram adicionados testes de regressão para shell e PowerShell.
* O bootstrap passou a restringir diretórios e arquivos `.ai/state` ao usuário
  atual (0700/0600 em POSIX e ACL somente do proprietário no Windows), inclusive
  entradas existentes durante `--apply`, preservando seu conteúdo.

---

# Versão 1.4.0

Status da release

Release histórica do repositório predecessor; publicada em 2026-11-01; nenhuma tag ou artefato público foi migrado

Tipo de release

Distribuição neutra em relação a fornecedores

## Adicionado

* Adicionado um workflow opcional de auditoria de dívida técnica, somente leitura, com schema e template de relatório para projetos clientes, incluindo requisitos de evidências, contraevidências, esforço e priorização.
* Adicionados espelhos PT-BR do workflow, schema e template de relatório da auditoria de dívida técnica, com sincronização do template de projeto, das orientações de qualidade, dos registros e do conhecimento dos agentes afetados.
* Adicionado um caminho opcional, solicitado explicitamente, para proposta inicial de direção visual no Design System Analyst e nos artefatos `DESIGN.md`, com classificação de evidências, aprovação e salvaguardas para tokens existentes.
* Adicionadas orientações condicionais `ENGINEERING_MOTION_DESIGN` sobre intenção de movimento, coreografia, comportamento para movimento reduzido, neutralidade de implementação e revisão baseada em evidências; atualizados o handoff de design e o relatório de performance.
* Sincronizadas em PT-BR as orientações do caminho opcional de direção visual; nenhum catálogo externo foi copiado.
* Adicionadas verificações de qualidade condicionais para workflows de IA, autorização em nível de recurso e confirmação de ações externas consequentes, além de um checklist condicional de integração de APIs no Field Guide existente.
* Sincronizadas em PT-BR as novas orientações de qualidade, QA-Security e APIs; nenhum módulo, agente, dependência, CLI ou fase obrigatória de workflow foi adicionado.
* Aprovados quatro módulos suplementares de Knowledge como referências opcionais na release `v1.4.0`, com limites explícitos contra adoção obrigatória e instalação ou integração de ferramentas externas.
* Adicionado o registro da avaliação independente Elephant-Goldfish: a compreensão em sessão nova passou com ressalvas; crítica e prontidão para implementação não passaram. Não se afirma sucesso do piloto nem prontidão para produção.

## Alterado

* Fortalecidas as orientações de qualidade para operações de ferramentas que transformam arquivos e para revisão de artefatos visuais renderizados; validação estrutural, por si só, não é aprovação visual.
* Retirado o módulo suplementar proposto de pesquisa com usuários antes da release, após uma simulação somente documental; nenhum piloto com participantes reais foi realizado.
* Mantidas inalteradas a sequência padrão de desenvolvimento, a versão da release do Framework e a superfície de dependências neutra em relação a fornecedores. A adoção seletiva foi registrada no ADR-006, a retirada do módulo no ADR-007, a orientação de direção visual no ADR-008, as orientações de workflow de IA, autorização e APIs no ADR-009 e os limites do GitHub MCP opcional no ADR-011. Nenhuma CLI, dependência de runtime ou fase obrigatória de workflow foi adicionada ao caminho padrão `generic`.
* Mantidos `generic` como padrão e `v1.3.0` intacta. A adoção de motion design está registrada no ADR-013; nenhuma CLI, dependência de runtime, skill externa obrigatória ou fase de workflow foi adicionada.
* Tornadas neutras em relação a modelos e harnesses as especificações canônicas de agentes e os perfis de execução; integrações específicas de plataforma permanecem em adapters opcionais.
* Atualizados status, índices, registros e validação de locale dos módulos em EN-US/PT-BR para refletir a adoção opcional aprovada, mantendo inalterados o grafo obrigatório de dependências, o padrão `generic` e a `v1.3.0` publicada.
* Versionados os módulos de Knowledge atualizados e adicionadas verificações de locale para confirmar versões correspondentes nos quatro espelhos opcionais aprovados.
* Mantida opcional e desativada por padrão a configuração GitHub MCP do Framework; quando habilitada explicitamente, usa uma imagem fixada, uma superfície de ferramentas MCP somente leitura e callback OAuth em loopback. Ela não é copiada para projetos clientes.
* Separada a cobertura PT-BR da tag publicada `v1.3.0` das traduções de alterações pós-tag, e alinhado o validador PowerShell ao baseline de tradução `1.3.0`.
* Atualizadas as evidências de identidade e proveniência do Graphify, incluindo a distinção do site oficial sobre `graphiffy.com`; o módulo foi aprovado como opcional, mas a proveniência entre fonte e build permanece sem solução e nenhum uso adicional da ferramenta está autorizado.
* Fortalecido o workflow de release com validação estrita de tags estáveis, verificação do commit testado, gate de CI multiplataforma, empacotamento somente leitura e publicação com privilégio mínimo. Por decisão do responsável, a publicação não usa GitHub Environment nem gate de aprovação manual: o push de uma tag estável correspondente publica automaticamente após a validação. O push exige autorização separada do responsável e é o único gatilho de release do workflow. Como o repositório tem um único responsável, rulesets de branch/tag não são necessários; acesso de escrita/admin exclusivo do responsável e autorização separada antes do push da tag são os controles operacionais. Reavaliar se o acesso de escrita for ampliado.
* Ampliada a suíte de regressão do bootstrap PowerShell no Windows para verificar que omitir `-Adapter` seleciona o padrão `generic`.
* Esclarecido que os validadores locais não exercitam a geração dos archives de release, que depende das verificações multiplataforma do commit marcado.
* Alinhados os exemplos de configuração e o status do roadmap ao baseline publicado `v1.3.0`.
* Identificado o PDF da auditoria de segurança de 2026-10-19 como evidência histórica; sua data e seus achados não são apresentados como auditoria atual.
* Alinhado o status da capa do PDF histórico da auditoria de segurança à conclusão do sumário executivo; o snapshot permanece datado de 2026-10-19.
* Definidos no ADR-012 o escopo de tradução e os limites de autoridade; adicionados espelhos PT-BR do overview, roadmap, changelog, registros ADR públicos ativos e dos quatro módulos suplementares de Knowledge. Verificações dedicadas exigem os espelhos suplementares e validam seu status opcional aprovado e sua estrutura, sem incluí-los no grafo obrigatório de dependências.
* Agrupados os documentos públicos traduzidos em `locales/pt-BR/` e atualizada a validação de paridade de locale. A organização da fonte EN-US e dos espelhos PT-BR foi registrada no ADR-015.
* Removidos os aliases PT-BR da raiz e o playbook legado de Framework, já substituído. O guia-fonte de design/performance foi movido para `docs/reference/` porque o Knowledge canônico cita seu racional; validadores e o gerador da auditoria foram atualizados sem reescrever o PDF histórico.
* Mantido um único arquivo de release contendo os dois pacotes de idioma; o bootstrap continua selecionando explicitamente o idioma do projeto.

---

# Versão 1.3.0

Status da release

Estável

Tipo de release

Distribuição neutra em relação a fornecedores

---

## Adicionado

* Adicionados scripts nativos de bootstrap para macOS/Linux e Windows PowerShell, com comportamento seguro de dry-run e cópia somente de arquivos ausentes em projetos novos e existentes.
* Adicionadas seleção explícita dos idiomas `en-US`/`pt-BR` e informações sobre cobertura de tradução.
* Adicionados adapters opcionais `generic`, `codex`, `claude`, `gemini` e `opencode`.
* Adicionado o ponto de entrada neutro `LF_ENGINEERING.md` para projetos e um template de projeto traduzido para PT-BR.
* Adicionados validadores nativos do Framework/bootstrap, testes reproduzíveis do bootstrap e matriz do GitHub Actions para Ubuntu, macOS e Windows.
* Adicionadas orientações de contribuição, segurança, issues e pull requests em EN-US e PT-BR.
* Adicionada documentação bilíngue de testes que cobre a matriz local e de CI.
* Adicionadas verificações estruturais de paridade do template PT-BR para hierarquia de títulos, tabelas, blocos de código e limites de comentários HTML.
* Adicionadas traduções PT-BR dos workflows, protocolos e schemas canônicos, com validação de paridade estrutural.
* Adicionadas traduções PT-BR da documentação canônica dos agentes e dos módulos de Knowledge estáveis, com validação de correspondência de arquivos e paridade estrutural.
* Atualizadas as etapas de checkout do GitHub Actions para `actions/checkout@v5`, para o runtime Node.js 24.
* Tornada determinística entre localidades de runners a validação de placeholders e fortalecida a resolução de fronteiras do PowerShell em raízes do sistema de arquivos.
* Ajustada a asserção de preservação do bootstrap Windows para aceitar separadores de caminho nativos.
* Adicionados testes de regressão de fronteira com symlinks/junctions aos bootstraps nativos, para impedir acesso a caminhos do Framework por links de diretório.
* Adicionado um workflow reproduzível de release com tag que cria arquivos compactados e checksums SHA-256.
* Atualizada a auditoria de segurança regenerável para o template neutro em relação a fornecedores, o adapter OpenCode V2 atual e o bootstrap que copia somente arquivos ausentes.
* Removidos dos exemplos de conhecimento publicados os caminhos de sistema de arquivos específicos do mantenedor.

## Alterado

* Definido `generic` como modo padrão do bootstrap; `PROJECT_TEMPLATE/` não exige mais OpenCode.
* Documentado EN-US como idioma-fonte técnico e PT-BR como tradução sincronizada.
* Alinhados o workflow canônico e o playbook legado com `Implementation / selected CLI` em vez de uma implementação específica de fornecedor.

## Nota de escopo

As bibliotecas canônicas `agents/` e de Knowledge estável possuem espelhos PT-BR. As quatro avaliações suplementares propostas de Knowledge permanecem fora do gate obrigatório de locale e são identificadas explicitamente no status de tradução. Prompts legados de `SPECS.md` em português são espelhados como artefatos de configuração, não apresentados como traduções da fonte inglesa. A execução nativa em Windows, a verificação autenticada do repositório/Actions e os arquivos/checksums da release foram confirmados para a release estável `v1.3.0`.

---

# Versão 1.2.0

Status da release

Em revisão

Tipo de release

Segurança, workflow, performance e limpeza da publicação

---

## Adicionado

* Gate de fronteira de confiança e prompt injection para QA-Security.
* Matriz de aplicabilidade de segurança para injection, XSS, identidade/acesso, segredos e deployment/configuração.
* Verificações de estado local, artefatos temporários, retenção e permissões do sistema de arquivos.
* ADR-001 documentando as decisões de fronteira do Framework, bootstrap e estado local.
* Workflow condicional de design-performance para projetos web e visuais, com validação mobile/desktop separada e protocolo reutilizável de relatório.

## Alterado

* Migrado o template de projeto do objeto obsoleto `permission` do OpenCode V1 para regras ordenadas `permissions` do OpenCode V2.
* Leituras do Framework são permitidas para projetos clientes, enquanto edições nele são negadas pelo template.
* Bootstrap de macOS e PowerShell agora recusa destinos não vazios, preserva arquivos ocultos do template, escapa caminhos, valida JSON e substitui somente a configuração gerada.
* Adicionadas regras de ignore na raiz e no template para caches locais de workflow e validação.
* Restringido o estado atual de `workflow-graph/` a permissões Unix exclusivas do proprietário.
* Adicionados `ENGINEERING_DESIGN_PERFORMANCE`, `PERFORMANCE_VALIDATION.md`, schema/template do relatório de performance e pontos de aceite por rota/perfil em todo o workflow.
* Limpa a superfície de publicação removendo placeholders de projetos clientes na raiz, material de continuidade desatualizado, dependências locais de OpenCode e cache Python gerado; estado do mantenedor e de workflow-graph foi arquivado fora da raiz, preservando o template de cliente e as evidências de auditoria.
* Adicionados comandos nativos de adoção por dry-run e cópia somente de arquivos ausentes para macOS/Linux e Windows PowerShell; arquivos existentes do projeto e configuração OpenCode são preservados.

## Observações

Projetos clientes existentes podem usar os comandos seguros de adoção, mas ainda precisam migrar ou mesclar manualmente uma configuração OpenCode existente. A execução nativa em Windows permanece como acompanhamento, pois a validação usou PowerShell multiplataforma no host de auditoria.

---

# Versão 1.1.0

Status da release

Estável

Tipo de release

Evolução menor do Framework

---

## Adicionado

### Agentes de IA

Adicionados dois novos agentes especializados de engenharia:

* Agente Design System Analyst.
* Agente Engineering Knowledge Extractor.

Cada agente inclui:

* README.
* CONTEXT.
* KNOWLEDGE.
* CONFIGURATION.
* SPECS.
* CHANGELOG.

### Agente Design System Analyst

* Analisa referências visuais (capturas de tela, mockups, interfaces) e produz documentação de engenharia estruturada.
* Artefato principal: `DESIGN.md`.
* Posicionado condicionalmente entre Product Owner e Software Architect.
* Abrange identidade visual, paleta de cores, tipografia, espaçamento, layout, componentes, interações, acessibilidade, design tokens e considerações de implementação frontend.

### Agente Engineering Knowledge Extractor

* Transforma projetos concluídos em conhecimento de engenharia reutilizável.
* Artefato principal: `PROJECT_KNOWLEDGE.md`.
* Posicionado após a aprovação de entrega pelo Tech Lead.
* Abrange resumo do projeto, stack técnica, decisões de engenharia, novas tecnologias, novo conhecimento de engenharia e recomendações de melhoria do Framework.

### Schemas

* `DESIGN.schema.md`.
* `PROJECT_KNOWLEDGE.schema.md`.

### Adapters OpenCode

* `.opencode/agents/design-system-analyst.md`.
* `.opencode/agents/engineering-knowledge-extractor.md`.

### Atualizações de documentação

* Atualizado `AGENT_INTERACTION_MAP.md` com os dois novos agentes, novo pipeline, regras de handoff e pontos de decisão.
* Atualizado `knowledge/REGISTRY.md` com os dois novos agentes.
* Atualizado `knowledge/INDEX.md` com os novos consumidores primários.
* Atualizado `.ai/contracts.md` com `DESIGN.md` e `PROJECT_KNOWLEDGE.md`.
* Atualizado `workflows/STANDARD_DEVELOPMENT.md` com os dois novos agentes.
* Atualizado `.opencode/orchestrator.md` com os dois novos agentes e regras de seleção.
* Atualizado `ROADMAP.md` com as entregas da v1.1.

---

## Alterado

Nenhuma alteração.

Todas as mudanças são aditivas. Nenhum comportamento existente foi alterado.

---

## Removido

Nada.

---

## Observações

A versão 1.1.0 introduz dois agentes especializados e preserva compatibilidade retroativa completa com a v1.0.0.

O Design System Analyst é condicional: atua somente quando existem referências visuais.

O Engineering Knowledge Extractor atua após a entrega: não bloqueia a entrega e suas recomendações exigem revisão humana.

Todos os agentes, workflows, módulos de conhecimento e regras de governança existentes permanecem inalterados.

---

# Releases futuras

Versões subsequentes devem registrar somente mudanças de engenharia concluídas.

Ideias planejadas pertencem ao documento `ROADMAP.md`.

O CHANGELOG deve permanecer um registro histórico somente de melhorias implementadas.

---

# Versão 1.0.0

Status da release

Estável

Tipo de release

Release inicial do Framework

---

## Adicionado

### Fundação de engenharia

* Release inicial do LF Engineering Framework.
* Filosofia de engenharia e princípios fundamentais.
* Workflow padronizado de engenharia assistida por IA.
* Modelo de governança do Framework.
* Estratégia de versionamento.

### Sistema de conhecimento

* Arquitetura completa de Engineering Knowledge.
* Módulo Engineering Foundations.
* Módulo Engineering Workflow.
* Módulo Engineering Standards.
* Módulo Engineering Quality.
* Módulo Engineering Decisions.
* Módulo Engineering Artifacts.
* Módulo Engineering Templates.
* Módulo Engineering Continuous Improvement.
* Módulo Engineering AI Collaboration.
* Módulo Engineering Agent Guidelines.
* Módulo Engineering Field Guide.

### Agentes de IA

Adicionados os primeiros agentes especializados oficiais de engenharia:

* Agente Prompt Architect.
* Agente Product Owner.
* Agente Software Architect.
* Agente Sprint Planner.
* Agente Code Reviewer.
* Agente Quality Assurance & Security.
* Agente Documentation & Technical Writer.
* Agente Tech Lead.

Cada agente inclui:

* README.
* CONTEXT.
* KNOWLEDGE.
* CONFIGURATION.
* CHANGELOG.

### Documentação

* Documentação do projeto na raiz.
* Mapa de interação entre agentes.
* Documentação do Framework.
* Roadmap.
* Organização do repositório.

---

## Alterado

Nenhuma alteração.

Esta é a release pública inicial.

---

## Removido

Nada.

---

## Observações

A versão 1.0.0 estabelece a primeira implementação completa do LF Engineering Framework.

Esta release concentra-se em criar uma metodologia estruturada de engenharia, apoiada por agentes de IA especializados e uma base compartilhada de conhecimento de engenharia.

Versões futuras priorizarão refinamento em vez de expansão, preservando a simplicidade e a capacidade de manutenção do framework.

---

# Releases futuras

Versões subsequentes devem registrar somente mudanças de engenharia concluídas.

Ideias planejadas pertencem ao documento `ROADMAP.md`.

O CHANGELOG deve permanecer um registro histórico somente de melhorias implementadas.
