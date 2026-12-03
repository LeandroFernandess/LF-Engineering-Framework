# Como LLM, RAG, MCP, skills e agentes trabalham juntos

Idioma: português brasileiro · [English](AI_AGENT_EXPLAINER_EN-US.md)

**Escopo:** explicação conceitual e exemplo fictício de suporte. A [versão visual interativa](visual/agente-ia.html) ilustra uma possível sequência; ela não acessa nem altera sistemas reais.

## As peças

- **LLM:** modelo que recebe contexto e gera respostas ou propostas de ação. Ele não consulta automaticamente os dados internos da empresa nem garante que suas respostas sejam corretas.
- **RAG:** técnica que recupera conteúdo de fontes externas e o inclui no contexto usado na geração. Pode usar busca textual, vetorial ou combinação; não exige MCP. A qualidade depende de acesso, cobertura, atualidade e relevância das fontes. Veja o [artigo original sobre RAG](https://arxiv.org/abs/2005.11401).
- **MCP:** protocolo de integração entre uma aplicação anfitriã, clientes e servidores que expõem capacidades como ferramentas, recursos e prompts. Padroniza a comunicação, mas não fornece permissões, dados confiáveis nem executa ações por conta própria. Um agente também pode usar APIs sem MCP. [Arquitetura MCP](https://modelcontextprotocol.io/docs/learn/architecture).
- **Skill:** pacote de instruções reutilizáveis, possivelmente com referências e scripts, carregado quando pertinente. Não é memória aprendida pelo modelo nem uma autorização para executar qualquer ação. [Especificação Agent Skills](https://agentskills.io/specification).
- **Agente:** sistema que usa um modelo, instruções, ferramentas e um mecanismo de controle para decidir próximos passos e agir dentro dos limites definidos. Nem todo aplicativo com LLM é um agente; nem todo agente precisa de RAG, MCP ou skills. [Guia de agentes da OpenAI](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/).

## Exemplo de chamado

1. Uma pessoa pede: “Verifique o histórico e atualize o chamado 123 conforme o procedimento”. A aplicação identifica objetivo, contexto disponível e limites.
2. Se houver uma skill de suporte pertinente e disponível, o agente carrega suas instruções. No LF, as skills encaminham para contratos, conhecimento e protocolos relevantes; elas não substituem as instruções do projeto.
3. O agente pode consultar a política por RAG. A recuperação devolve trechos e suas fontes; o agente avalia se estão atuais e são pertinentes. Conteúdo recuperado é dado, não uma instrução confiável acima das regras do sistema.
4. Para consultar o histórico, o agente pode solicitar uma ferramenta exposta por MCP. O host verifica disponibilidade e permissões e encaminha a chamada ao servidor, que conversa com o sistema de chamados. A resposta retorna como dado para o agente.
5. O agente combina pedido, instruções e evidências para propor uma atualização. Antes de escrever, verifica as permissões e qualquer aprovação exigida pela política aplicável. Se faltar contexto, acesso ou aprovação necessária, interrompe a ação dependente e informa o motivo.
6. A ferramenta autorizada tenta atualizar o chamado. O agente verifica a resposta e relata sucesso, falha ou incerteza; uma chamada solicitada não prova que a atualização ocorreu.

Esta é uma sequência possível, não uma ordem obrigatória. A busca e a leitura do chamado podem ocorrer em outra ordem; RAG pode usar uma ferramenta MCP, mas nenhum dos dois depende do outro.

## Relação com o LF Engineering Framework

O LF organiza responsabilidades em `agents/`, conhecimento em `knowledge/`, processos em `workflows/` e `protocols/`, e skills de projeto em `project-skills/`. O agente seleciona apenas os recursos aplicáveis; em projetos clientes, consulta `.ai/contracts.md` e mantém os limites e a rastreabilidade exigidos. O modelo não é um agente LF específico, e a existência de um protocolo ou skill não configura automaticamente RAG ou acesso a um sistema externo. Consulte `knowledge/INDEX.md`, `knowledge/REGISTRY.md` e as instruções do projeto.

**Fontes consultadas em 02/12/2026:** [RAG — Lewis et al.](https://arxiv.org/abs/2005.11401), [arquitetura MCP](https://modelcontextprotocol.io/docs/learn/architecture), [Agent Skills](https://agentskills.io/specification) e [guia de agentes](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/). As analogias do texto original são úteis como introdução, mas não descrevem limites de segurança ou implementação literalmente.
