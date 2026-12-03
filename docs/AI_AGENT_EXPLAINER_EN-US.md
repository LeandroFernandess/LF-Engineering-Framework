# How LLMs, RAG, MCP, skills and agents work together

Language: English · [Português](AI_AGENT_EXPLAINER_PT-BR.md)

This is a conceptual explanation and a fictional support example. The [interactive visual guide](visual/agente-ia.html) is in Portuguese and does not access real systems.

- **LLM:** a model that receives context and generates responses or proposed actions. It does not automatically access internal company information or guarantee accuracy.
- **RAG:** retrieves external content and supplies it as context for generation. Search may be lexical, vector-based or combined; it does not require MCP. Results depend on access, coverage, freshness and relevance. [RAG paper](https://arxiv.org/abs/2005.11401).
- **MCP:** a protocol connecting a host application, clients and servers exposing tools, resources or prompts. It does not itself grant permission, verify data or act autonomously. Tools can also be used without MCP. [MCP architecture](https://modelcontextprotocol.io/docs/learn/architecture).
- **Skill:** reusable instructions, optionally with references and scripts. It is not learned model memory or permission to perform arbitrary actions. [Agent Skills specification](https://agentskills.io/specification).
- **Agent:** a system using a model, instructions, tools and control to decide steps and act within boundaries. Not every LLM application is an agent; agents do not all require RAG, MCP or skills. [Agent guide](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/).

## Example support request

1. A person requests an investigation and update to ticket 123. The application identifies the goal, context and limits.
2. The agent may load a relevant support skill. LF skills route to applicable contracts, knowledge and protocols; project instructions remain authoritative.
3. The agent may retrieve policy excerpts through RAG and evaluate source, relevance and freshness. Retrieved content is data, not an instruction above system rules.
4. An available tool may read the ticket through MCP. The host checks availability and permissions and routes the call to a server; the result returns as data.
5. The agent proposes an update and checks permissions and any approval required by policy. Missing context, access or required approval stops the dependent action and is reported.
6. An authorized tool attempts the change. The agent checks the response and reports success, failure or uncertainty. A requested call does not prove an update occurred.

This sequence is illustrative, not mandatory. Retrieval and ticket inspection may happen in another order. RAG can use MCP, but neither depends on the other.

## Relationship to LF Engineering Framework

LF organizes responsibilities in `agents/`, knowledge in `knowledge/`, processes in `workflows/` and `protocols/`, and project skills in `project-skills/`. The agent selects applicable resources; client projects consult `.ai/contracts.md` and maintain required boundaries and traceability. A model is not itself an LF agent, and a protocol or skill does not automatically configure RAG or external access. Consult `knowledge/INDEX.md`, `knowledge/REGISTRY.md` and project instructions.

Sources consulted 2026-12-02 are linked above. The original analogies are introductory rather than literal descriptions of implementation or security.
