# Knowledge de engenharia LF

Baseline publicada do Framework: 1.6.0
Status: Biblioteca estável com manutenção pós-tag; versões dos módulos são independentes.
Responsável: Leandro Fernandes

---

# Objetivo

O LF Engineering Knowledge é a camada oficial de conhecimento orientada a IA
do LF Engineering System.

Ele fornece orientações estruturadas, modulares e reutilizáveis para pessoas e
agentes de IA. O Knowledge faz parte do conjunto canônico do Framework, junto
com agentes, workflows, protocolos e schemas. O antigo manuscrito não é uma
autoridade operacional separada.

---

# Filosofia

O Framework fornece orientações canônicas.

O Knowledge organiza orientações por domínio.

Os Agents executam.

---

# Objetivos

O LF Engineering Knowledge tem cinco objetivos principais:

- Padronizar o conhecimento consumido pelos agentes de IA.
- Garantir consistência em todas as decisões de engenharia.
- Eliminar instruções duplicadas entre agentes.
- Simplificar a manutenção do conhecimento de IA.
- Manter cada agente alinhado ao LF Engineering Framework.

---

# Arquitetura

O LF Engineering Knowledge é organizado em módulos independentes.

Cada módulo representa um único domínio de engenharia.

Cada módulo tem uma responsabilidade e pode ser consumido por um ou mais
agentes de IA.

Nenhum módulo deve duplicar conhecimento de outro módulo.

O Framework é sempre a fonte autorizada.

---

# Fluxo do conhecimento

```text
Solicitação do projeto e orientações aplicáveis do Framework
            │
            ▼
Módulos de Knowledge aplicáveis
            │
            ▼
Agentes de engenharia de IA
            │
            ▼
Entregáveis do projeto
```

---

# Princípios de design

Todo módulo de conhecimento deve seguir estes princípios:

## Responsabilidade única

Cada módulo deve tratar apenas um domínio de engenharia.

---

## Sem duplicação

O conhecimento deve existir em apenas um módulo.

Outros módulos devem referenciá-lo em vez de duplicá-lo.

---

## Informação estruturada

Os módulos priorizam informação estruturada em vez de explicações longas.

O conhecimento deve ser otimizado para recuperação.

---

## Consistência

Todo módulo deve seguir o mesmo template e estilo de escrita.

---

## Modularidade

Os módulos devem ser independentes sempre que possível.

Os agentes de IA devem consumir somente os módulos necessários para suas
responsabilidades.

---

# Ciclo de vida do módulo

Todo módulo segue o mesmo ciclo de vida:

1. Criado
2. Revisado
3. Aprovado
4. Publicado
5. Atualizado
6. Depreciado (quando aplicável)

---

# Fonte da verdade

O conjunto canônico do Framework é a fonte da verdade para suas orientações.
Os módulos de Knowledge fazem parte desse conjunto. As decisões de projeto usam
as orientações aplicáveis e são registradas nos próprios registros de decisão do projeto.

---

# Consumo pelos agentes

Os agentes de IA devem consumir somente os módulos necessários para sua
especialização.

Isso minimiza sobrecarga de contexto e melhora a qualidade das respostas.

Os módulos necessários para cada agente estão documentados no diretório
`agents/`.

---

# Versionamento

As versões dos módulos de Knowledge evoluem independentemente da versão de release do Framework.

Toda atualização significativa deve incluir:

- Incremento de versão
- Changelog
- Data atualizada
- Referência à versão do Framework de origem

---

# Diretrizes de contribuição

Antes de modificar qualquer módulo:

- verifique as orientações canônicas relacionadas do Framework;
- confira os módulos relacionados;
- evite informação duplicada;
- preserve a consistência;
- atualize o Histórico de versões quando aplicável.

---

# Estrutura de diretórios

```text
knowledge/

├── INDEX.md
├── README.md
├── ENGINEERING_FOUNDATIONS.md
├── ENGINEERING_WORKFLOW.md
├── ENGINEERING_ARTIFACTS.md
├── ENGINEERING_DECISIONS.md
├── ENGINEERING_STANDARDS.md
├── ENGINEERING_QUALITY.md
├── ENGINEERING_DESIGN_PERFORMANCE.md
├── ENGINEERING_MOTION_DESIGN.md
├── ENGINEERING_AI_COLLABORATION.md
├── ENGINEERING_AGENT_GUIDELINES.md
├── ENGINEERING_TEMPLATES.md
├── ENGINEERING_FIELD_GUIDE.md
├── ENGINEERING_CONTINUOUS_IMPROVEMENT.md
├── ENGINEERING_ELEPHANT_GOLDFISH.md (módulo suplementar opcional aprovado)
├── ENGINEERING_AGENT_GRAPH_FLOW.md (módulo suplementar opcional aprovado)
├── ENGINEERING_RTK.md (módulo suplementar opcional aprovado)
└── ENGINEERING_GRAPHIFY.md (módulo suplementar opcional aprovado)
```

---

## Módulos suplementares opcionais aprovados

`ENGINEERING_ELEPHANT_GOLDFISH.md` foi aprovado para uso opcional por tarefa.
Não faz parte do grafo obrigatório de dependências nem cria um gate universal de
design ou artefato exigido.

`ENGINEERING_AGENT_GRAPH_FLOW.md` foi aprovado como orientação opcional de
execução e evidências. Não faz parte do grafo obrigatório de dependências.
Instalar ou integrar `agf` exige aprovação específica e separada do proprietário.

`ENGINEERING_RTK.md` foi aprovado como orientação opcional de filtragem de saída
de comandos e otimização de contexto. Não faz parte do grafo obrigatório de
dependências. Instalar ou integrar RTK exige aprovação específica e separada do
proprietário.

`ENGINEERING_GRAPHIFY.md` foi aprovado como orientação opcional sobre grafo de
conhecimento de código local-first e contexto estrutural. Não faz parte do grafo
obrigatório de dependências. A lacuna documentada de proveniência permanece sem
solução; novas instalações ou integrações exigem aprovação específica e separada
do proprietário.

# Declaração final

O LF Engineering Knowledge não pretende substituir o julgamento de engenharia.

Seu objetivo é fornecer uma camada de conhecimento consistente, estruturada e
manutenível que permita aos agentes de IA operar sob a mesma filosofia de
engenharia definida pelo LF Engineering Framework.
