# Designed to Scale: análise técnica e plano de aprendizado para o LF Engineering Framework

**Status:** estudo de referência em português, histórico e não normativo. Observações, links e versões refletem a data indicada no documento e podem mudar. Propostas, exemplos e prompts abaixo não são requisitos do Framework; prevalecem os artefatos canônicos e as instruções atuais do usuário.

**Integração:** [Avaliação LF](../evaluations/DESIGNED_TO_SCALE_2026-12-02.md); orientações operacionais em `knowledge/ENGINEERING_MOTION_DESIGN.md` e na skill `lf-system-design-learning`.

**Preparado em:** 1º de dezembro de 2026<br>
**Objetivo:** fornecer a um agente de pesquisa um briefing para investigar o Designed to Scale, compreender padrões de arquitetura visual e animação e propor como eles podem aprimorar o LF Engineering Framework.
**Site origem:** https://designed-to-scale.vercel.app/

> Este documento analisa o produto publicado e fontes públicas. Não contém o repositório original, que não foi localizado publicamente, nem presume detalhes internos do LF Engineering Framework que não tenham sido documentados pelo seu responsável.

## 1. Resumo executivo

Designed to Scale é um curso interativo de system design criado por Dilum Sanjaya. Cada tópico é apresentado como uma sequência de etapas narradas e ilustradas: a pessoa acompanha uma arquitetura, observa conexões ou pacotes percorrerem o diagrama e vê métricas e explicações mudarem conforme a etapa.

A interface foi observada diretamente em 1º de dezembro de 2026. Ela apresenta 40 aulas em nove módulos, navegação por etapas, controles de avançar/voltar, pausa e replay, indicadores de métricas e diagramas SVG. Na cena examinada, o SVG estava organizado em camadas distintas para grade, piso, ligações, pacotes, entidades e sobreposições.

**Não foi encontrado um repositório oficial público do curso.** Uma resposta atribuída ao autor em 18 de novembro de 2026 dizia que ele poderia abrir o projeto no futuro, mas que pretendia continuar adicionando conteúdo por conta própria naquele momento. A pesquisa também encontrou um repositório comunitário que se declara inspirado no curso e reconstruído; ele não deve ser tratado como o código original.

A leitura técnica mais provável é: aplicação web de página única servida pela Vercel, conteúdo conduzido por etapas, renderização vetorial SVG e animações compostas por movimento programático e efeitos CSS. Uma auditoria independente do bundle publicado relata JavaScript sem framework de interface, Vite e LightningCSS, projeção isométrica 2:1 e pacotes animados ao longo de caminhos SVG. Essas afirmações são de uma fonte secundária e devem permanecer identificadas como tal até serem confirmadas por uma fonte primária.

## 2. Como interpretar a evidência

Use estes rótulos em qualquer extensão desta pesquisa:

- **[OBSERVADO]**: visto diretamente na interface publicada ou no DOM/CSS acessível durante a inspeção.
- **[FONTE PRIMÁRIA]**: declarado pelo autor ou exibido em seus canais oficiais.
- **[AUDITORIA SECUNDÁRIA]**: análise técnica feita por outra pessoa sobre o bundle publicado.
- **[INFERÊNCIA]**: explicação plausível derivada de observações, ainda sem confirmação do autor ou do código-fonte.
- **[NÃO CONFIRMADO]**: informação para a qual não se encontrou evidência suficiente.

Não misture essas categorias. A existência de um arquivo JavaScript compilado, por exemplo, não prova por si só qual framework ou ferramenta de build foi usada.

## 3. Repositório e proveniência

### Resultado da busca

- O curso é apresentado no portfólio de Dilum Sanjaya e direcionado ao domínio [designed-to-scale.vercel.app](https://designed-to-scale.vercel.app/). **[FONTE PRIMÁRIA]**
- A busca pelo nome do projeto e pelo usuário GitHub do autor não encontrou um repositório oficial identificável. O [perfil GitHub de Dilum Sanjaya](https://github.com/dilums) é a referência para novas verificações, mas a ausência de um resultado nesta pesquisa não prova que nunca exista um repositório privado, não indexado ou publicado no futuro.
- Uma conversa atribuída ao autor, reproduzida em um espelho público de X, registra a intenção de talvez abrir o código no futuro e a decisão de continuar desenvolvendo o conteúdo por conta própria naquele momento. É uma fonte social reproduzida por terceiro, portanto menos forte que uma página oficial. [Registro do post e da resposta](https://www.nitter.cf/DilumSanjaya/status/2122373063560110320).
- O repositório [ravichow/system-design-labs](https://github.com/ravichow/system-design-labs) descreve-se como inspirado no Designed to Scale e reconstruído com módulos adicionais. **É uma implementação independente**, não o repositório original. Não use a tecnologia ou o README desse projeto como prova da stack do site de Dilum.

### Regra para pesquisas futuras

Antes de concluir que o repositório continua indisponível, o agente deve verificar o portfólio do autor, o perfil GitHub e os canais públicos mais recentes. Registrar a data da verificação. Não inferir um repositório a partir de um clone, fork ou projeto que apenas usa o mesmo estilo.

## 4. Produto e currículo observados

A navegação da interface mostrava 40 aulas distribuídas nos módulos abaixo:

| Módulo | Aulas | Conteúdo observado |
|---|---:|---|
| 01. Foundations | 3 | Jornada de uma requisição, latência e throughput, estimativas de ordem de grandeza |
| 02. Scaling | 5 | Escala vertical e horizontal, balanceamento, serviços sem estado, cache, CDN |
| 03. Data & Storage | 11 | SQL e NoSQL, índices, mecanismos de armazenamento, replicação, sharding, hashing consistente, IDs, CAP, consenso, transações, arquivos e mídia |
| 04. Communication | 4 | REST/RPC/GraphQL, filas, pub/sub e eventos, atualizações em tempo real |
| 05. Reliability | 4 | Redundância e failover, rate limiting, timeouts e retries, observabilidade |
| 06. Architecture | 4 | Monólito e microsserviços, descoberta de serviços, sagas e transações distribuídas, processamento batch e stream |
| 07. Security | 3 | Autenticação, autorização, criptografia e segredos |
| 08. Shipping | 2 | Testes, CI/CD e deployments |
| 09. Whole Systems | 4 | HLD/LLD, design de URL shortener, news feed e chat |

O percurso de cada aula é organizado como uma linha do tempo de etapas. A tela combina:

1. título, objetivo e dificuldade;
2. diagrama principal;
3. métricas pertinentes à aula;
4. texto narrativo da etapa atual;
5. controles para avançar, voltar, pausar e repetir;
6. trilha de etapas e objetivos de aprendizagem.

Na aula “How a Request Travels”, por exemplo, a interface apresenta etapas como DNS, conexão, requisição, consulta ao banco e resposta. Na aula “Design a URL Shortener”, a narrativa percorre requisitos, estimativas, geração de códigos, cache, redirects, armazenamento, contagem de cliques e abuso. **[OBSERVADO]**

Uma auditoria secundária contou 445 passos no conjunto das aulas. Trate esse total como uma medição daquela auditoria, não como um valor permanente: aulas e etapas podem mudar. [Auditoria técnica independente](https://lijianfei.com/post/designed-to-scale-isometric-svg-engine/).

## 5. Arquitetura do sistema: modelo observável

O diagrama a seguir é uma **inferência de alto nível**, não uma arquitetura publicada pelo autor:

~~~mermaid
flowchart TD
  H["Vercel entrega HTML, CSS e JavaScript"] --> A["Aplicação web de página única"]
  A --> D["Dados da aula e etapa selecionada"]
  D --> R["Renderizador de cena SVG"]
  R --> M["Movimento dos pacotes e efeitos visuais"]
  A --> P["Preferências e progresso no navegador"]
~~~

### Componentes prováveis

1. **Entrega:** o domínio usa Vercel. A página observada carregou um bundle JavaScript do tipo module e uma folha CSS compilada.
2. **App shell:** contém navegação, busca, idioma, tema, módulos e progresso. A navegação da aula usa URLs com fragmento, por exemplo **#/design-url-shortener/1**.
3. **Conteúdo/estado da aula:** a etapa selecionada determina texto, objetos do diagrama, conexões, métricas, legenda e próxima ação.
4. **Renderizador:** converte a cena em elementos SVG, mantendo os elementos separados por camada.
5. **Motor de animação:** anima pacotes/conexões e aplica transições de UI e efeitos de estado.
6. **Persistência:** uma auditoria independente afirma que o progresso é salvo no armazenamento local do navegador. Não foi confirmado se todas as preferências seguem o mesmo mecanismo.
7. **Backend:** não foi observado um serviço de backend necessário para avançar nas aulas examinadas. Isso **não prova** que o produto não tenha APIs em outras áreas ou em versões futuras.

### O que não se deve afirmar sem nova evidência

- que existe ou não existe uma API para qualquer parte do produto;
- que o site é construído com React, Vue ou outro framework;
- que Practice, Design Lab e Cheatsheets estejam ativos na versão atual;
- que o bundle permaneça igual ao inspecionado;
- que os valores das métricas representem medições reais de infraestrutura.

## 6. Stack tecnológica e grau de confiança

| Elemento | Evidência | Confiança |
|---|---|---|
| Hospedagem em Vercel | Domínio público em vercel.app e portfólio do autor linkando o curso | Alta |
| Aplicação de página única | Navegação por fragmento da URL e carregamento da mesma casca de interface entre aulas | Alta |
| Bundle JavaScript e CSS compilados | Um script externo type=module e uma folha CSS identificados no DOM publicado | Alta |
| SVG como palco visual | Elemento svg.stage-svg e grupos de cena observados diretamente | Alta |
| JavaScript sem framework de UI | Relato de auditoria do bundle; não foi possível conferir o código-fonte original | Média |
| Vite + LightningCSS | Relato de auditoria independente | Média |
| Movimento de pacotes com requestAnimationFrame | Relato de leitura estática do bundle publicado | Média |
| Progresso em armazenamento local | Relato de auditoria independente | Média |
| Backend ausente | Nenhum backend foi necessário no percurso examinado; não há prova abrangente | Baixa |

A auditoria técnica informa que o desenho é feito com SVG nativo, sem React/Vue/Three.js/D3 como motor gráfico. Ela também menciona um uso pequeno de Canvas fora de tela para medir texto de idiomas com métricas mais difíceis. A forma precisa de expressar isso é: **Canvas não é o palco de renderização do diagrama; pode haver Canvas auxiliar para cálculo de texto, segundo a auditoria.**

## 7. Análise detalhada das animações

### 7.1 Cena vetorial, não vídeo

**[OBSERVADO]** O palco contém elementos SVG editáveis por camadas, com caminhos, formas, gradientes, filtros e texto. Em uma aula sobre requisições, o diagrama mostrava um cliente, um resolvedor DNS, a conexão entre eles, rótulos e um ponto representando tráfego. Ao repetir a etapa, o estado visual e a posição do ponto mudavam.

Isso permite que a animação responda ao estado da aula: pausar, repetir ou avançar não exige procurar um trecho de vídeo. Cada etapa pode compor uma nova cena e animar a diferença.

### 7.2 Projeção isométrica 2.5D

A auditoria independente atribui ao renderizador uma projeção semelhante a:

~~~text
screenX = 14 × (x + y)
screenY = 7 × (x - y) - height
~~~

A ideia é manter coordenadas lógicas para cada objeto e projetá-las em duas dimensões. A grade, os polígonos e as faces dos objetos dão aparência de volume sem uma cena 3D completa. O autor da auditoria descreve também ordenação por profundidade, semelhante ao painter’s algorithm, para desenhar os objetos que estão à frente depois dos que estão atrás.

**Uso para o LF:** documentar primeiro o sistema em coordenadas conceituais simples e deixar a projeção visual para um renderizador independente. A mesma arquitetura pode então ser mostrada em mapas, swimlanes ou diagramas 2.5D.

### 7.3 Objetos e conexões como entidades

A cena observada mantém grupos para definições de tema, grade, piso, ligações, pacotes, entidades, elementos sobrepostos e HUD. Isso sugere uma separação útil:

- **entidades:** clientes, servidores, bancos, caches, filas, resolvers;
- **ligações:** caminhos entre entidades, com direção e estilo;
- **pacotes/eventos:** símbolos que viajam ao longo de uma ligação;
- **overlays:** rótulos, cartões explicativos, falhas ou feedback;
- **HUD:** números e indicadores que pertencem à cena, mas não são nós de infraestrutura.

Evite desenhar tudo num único SVG monolítico. A divisão por camadas melhora previsibilidade, depuração e animações independentes.

### 7.4 Movimento ao longo do caminho

Segundo a auditoria secundária, o motor usa SVGPathElement.getTotalLength() e getPointAtLength() para localizar um pacote em qualquer ponto de uma conexão SVG. Um ciclo de animação com requestAnimationFrame atualiza a posição ao longo do percurso; assim, o mesmo mecanismo funciona para linhas retas e curvas.

A auditoria também relata limitação do delta de tempo para até 50 ms, evitando que um pacote salte longe ao retomar depois de uma aba em segundo plano. Os pacotes representam mensagens distintas — solicitação, resposta, heartbeat, consulta lenta e outras — e podem produzir uma indicação de falha ou sucesso ao chegar ao destino. **Esses detalhes vêm da auditoria publicada; não foram validados no repositório original.**

### 7.5 Animações de interface observadas

O CSS publicado inclui animações curtas e orientadas a estado, entre elas:

- entrada de conteúdo com opacidade e deslocamento vertical ou horizontal;
- valor de métrica que entra após ser atualizado;
- destaque temporário de um indicador alterado;
- pulso no pacote enquanto fica retido;
- anel/onda para sucesso e explosão/ícone para falha;
- pulsação para sinalizar atividade.

A interface oferece pausa e replay. Isso torna a animação uma ferramenta para inspeção, não apenas decoração.

### 7.6 Câmera e composição

A auditoria descreve um mecanismo de enquadramento automático que calcula o espaço ocupado pelas entidades, evita sobreposição com cartões do HUD e tenta manter o enquadramento anterior em mudanças pequenas. Essa espécie de histerese evita que a câmera fique tremendo a cada etapa; quando a arquitetura realmente cresce, ela ajusta o campo de visão.

A lógica é relevante para diagramas que evoluem durante uma explicação: o leitor deve perceber primeiro a mudança arquitetural, sem precisar reaprender a posição do diagrama a cada clique.

### 7.7 Métricas integradas à narrativa

Os indicadores da interface mudam junto com a etapa. No exemplo de requisição, há campos para DNS, conexão, servidor/requisição, download e total. No exemplo de URL shortener, os campos incluem tempo de redirect, leituras no armazenamento, códigos e links mantidos.

A regra didática é útil: cada métrica precisa responder à decisão que está sendo ensinada. Um indicador sem ligação com a mudança do diagrama cria ruído e deve ser removido.

### 7.8 Limitação de movimento

A folha CSS inspecionada continha uma regra de prefers-reduced-motion para parte da animação de voz. Não ficou comprovado que todas as animações do palco respeitem essa preferência.

**Recomendação para o LF:** tratar redução de movimento como requisito global. O modo reduzido deve substituir trajetórias contínuas por estados discretos, preservar o significado das mudanças e manter controles de pausa/replay acessíveis por teclado.

## 8. Princípios transferíveis ao LF Engineering Framework

Estes princípios são propostas de adaptação, não afirmações sobre as regras atuais do LF Engineering Framework. Antes de adotá-los, o agente deve ler a documentação canônica do LF e usar sua terminologia existente.

1. **Ensinar uma mudança de estado por etapa.** Cada passo deve responder: o que mudou, por que mudou, que custo ou benefício apareceu e qual risco foi introduzido?
2. **Separar conteúdo, estado e renderização.** O conteúdo define a explicação; o estado define a topologia/métricas atuais; o renderizador decide como mostrar a cena.
3. **Usar animação para carregar significado.** Um ponto em movimento representa uma requisição; uma replicação mostra a nova cópia; um nó em falha muda status e comportamento visível.
4. **Preservar o contexto entre etapas.** Manter posições e enquadramento quando possível; mover a câmera apenas quando a topologia realmente exigir.
5. **Tornar a simulação determinística.** Um replay deve reproduzir os mesmos estados e métricas, facilitando estudo, revisão e comparação.
6. **Conectar diagrama, texto e métricas.** A transição deve atualizar os três como uma única unidade didática.
7. **Expor controles de inspeção.** Pausar, avançar passo a passo, voltar e repetir são parte do modelo de aprendizagem.
8. **Declarar o que é simulado.** Métricas didáticas precisam ter contexto e unidades e não devem parecer telemetria real.
9. **Validar a gramática visual.** Nó, conexão, pacote, falha, latência, cache hit/miss e réplica precisam de convenções visuais consistentes.
10. **Planejar acessibilidade desde o motor.** Teclado, leitor de tela, contraste, redução de movimento e descrição textual do diagrama devem fazer parte da estrutura.

### Possíveis aplicações no LF

- Explicar a evolução de uma feature: requisito → arquitetura inicial → pressão de carga → decisão → novo trade-off.
- Comparar duas alternativas e mostrar como latência, disponibilidade, custo ou complexidade mudam.
- Ensinar fluxo de uma requisição, evento assíncrono, transação ou retry com animação de mensagens.
- Converter uma análise técnica em roteiro didático que outro agente consiga apresentar de forma repetível.
- Usar os mesmos dados de arquitetura para gerar explicação textual, Mermaid e cena interativa.

## 9. Modelo de dados independente sugerido

Abaixo está um exemplo original de estrutura declarativa. É um ponto de partida para prototipagem; não representa o formato interno do Designed to Scale.

~~~json
{
  "lessonId": "request-lifecycle",
  "title": "Caminho de uma requisição",
  "steps": [
    {
      "id": "dns-lookup",
      "purpose": "Mostrar a resolução de nome",
      "narration": {
        "summary": "O cliente pede ao resolver o endereço do serviço."
      },
      "scene": {
        "entities": [
          {"id": "client", "type": "browser", "position": [0, 0, 0]},
          {"id": "dns", "type": "resolver", "position": [4, 1, 0]}
        ],
        "links": [
          {"id": "lookup", "from": "client", "to": "dns", "kind": "request"}
        ],
        "events": [
          {"id": "query", "linkId": "lookup", "packetType": "dns-query"}
        ]
      },
      "metrics": [
        {"id": "dnsMs", "label": "DNS", "value": 20, "unit": "ms"}
      ],
      "insight": "Uma resposta em cache pode eliminar esta etapa nas próximas consultas."
    }
  ]
}
~~~

### Regras que o modelo deveria impor

- IDs únicos por aula e etapa;
- tipo de entidade pertencente a um catálogo validado;
- cada ligação referencia entidades existentes;
- cada evento referencia uma ligação existente;
- métrica tem unidade e explicação;
- cada etapa tem uma transição de entrada ou é marcada como estado inicial;
- evento de falha/sucesso é explícito e reproduzível;
- texto alternativo resume a cena sem depender do movimento.

## 10. Proposta de estrutura para uma futura skill do LF

A skill deveria ensinar um agente a pesquisar e transformar conhecimento em módulos do framework, sem se limitar a uma única referência visual.

~~~text
lf-system-design-learning/
├── SKILL.md
├── references/
│   ├── research-and-evidence.md
│   ├── system-design-lesson-patterns.md
│   ├── svg-scene-model.md
│   ├── animation-patterns.md
│   ├── accessibility-and-performance.md
│   └── mapping-to-lf-engineering.md
├── templates/
│   ├── lesson-spec.json
│   ├── source-evidence-table.md
│   └── animation-review.md
└── examples/
    ├── request-lifecycle.md
    └── architecture-evolution.md
~~~

### Fluxo sugerido para a skill

1. Receber tópico, público, profundidade e objetivo de aprendizagem.
2. Pesquisar documentação primária antes de blogs e clones.
3. Registrar fonte, data, afirmação e grau de confiança.
4. Montar o modelo conceitual antes da animação: atores, estados, conexões, falhas e métricas.
5. Escrever a sequência de etapas e identificar o antes/depois de cada decisão.
6. Mapear etapas a uma especificação de cena declarativa.
7. Descrever animações por intenção: qual evento acontece, que elemento se move, o que muda ao chegar e como pode ser pausado.
8. Gerar explicação, diagrama e lista de verificações.
9. Revisar a consistência técnica das fontes e marcar pontos incertos.
10. Comparar as conclusões com os conceitos documentados do LF Engineering Framework, sem inventar alinhamentos.

## 11. Instrução pronta para repassar ao agente de pesquisa

~~~text
Pesquise o projeto Designed to Scale, disponível em https://designed-to-scale.vercel.app/, e produza uma análise técnica para aprimorar o LF Engineering Framework.

Objetivo:
Entender o currículo, a arquitetura observável da aplicação, a tecnologia usada e principalmente o sistema de diagramas e animações. Recomendar princípios transferíveis para uma futura skill do LF, sem copiar identidade visual, código, texto ou conteúdo protegido.

Regras de pesquisa:
1. Comece pelo site e pelos canais oficiais do autor, Dilum Sanjaya.
2. Procure um repositório oficial atual. Pesquise no perfil GitHub do autor e nos links do portfólio. Não trate clones ou projetos “inspired by” como upstream.
3. Verifique as fontes na data da pesquisa. Indique quando o resultado é apenas “não encontrado”.
4. Priorize fonte primária para stack, autoria, licença e estado do produto. Use auditorias de terceiros como pistas técnicas e marque-as como secundárias.
5. Não tente contornar bloqueios do navegador, autenticação, controles de acesso ou políticas da página. Se o bundle não estiver acessível, registre a limitação e use fontes públicas alternativas.
6. Para cada afirmação técnica, classifique a evidência como observada, fonte primária, auditoria secundária, inferência ou não confirmada.
7. Não afirme que não há backend apenas porque as aulas funcionam sem login. Diferencie o fluxo observado do produto inteiro.
8. Leia a documentação canônica do LF Engineering Framework antes de propor integrações; se ela não estiver disponível, apresente apenas recomendações sem alegar alinhamento existente.

Investigue:
- módulos, aulas, etapas e padrões didáticos;
- composição da página e roteamento;
- entidades, conexões, mensagens e métricas do diagrama;
- como a projeção 2.5D é calculada, se houver evidência;
- como os pacotes se movem pelas conexões;
- como funcionam pausa, replay, transições, câmera, ordenação de profundidade, falha/sucesso;
- tecnologias confirmadas e tecnologias apenas alegadas;
- acessibilidade, performance, internacionalização e persistência, se houver evidência;
- diferença entre o produto original e reimplementações comunitárias.

Entregáveis:
A. Resumo executivo.
B. Tabela de fontes e evidências com links e datas.
C. Mapa do currículo.
D. Diagrama da arquitetura observável, com inferências marcadas.
E. Inventário de animações: gatilho, objeto, técnica, duração/frequência quando confirmada, significado didático, evidência e incerteza.
F. Recomendações para o LF Engineering Framework, separando princípios gerais de detalhes específicos do produto.
G. Esboço de uma skill: objetivo, entradas, fluxo de trabalho, referências, templates e critérios de qualidade.
H. Lista de perguntas ainda sem resposta.

Cite links junto das afirmações e não complete lacunas com suposições.
~~~

## 12. Critérios de qualidade para a pesquisa e a skill

Uma resposta futura do agente estará pronta para revisão quando:

- cada afirmação sobre o produto tiver uma fonte ou um rótulo de inferência;
- autoria e estado do repositório estiverem verificados na data mais recente;
- clone/reconstrução estiver claramente separado do projeto original;
- a análise de animação explicar intenção, evento e mudança de estado, não apenas que o SVG se move;
- métricas forem identificadas como simuladas ou reais, com evidência;
- houver pelo menos uma especificação de aula/etapa declarativa;
- recomendações estiverem conectadas a objetivos de aprendizagem do LF;
- lacunas e limitações forem explícitas;
- a skill resultar em artefatos reutilizáveis por outros agentes, não somente numa descrição do site.

## 13. Fontes consultadas

### Primárias

- [Designed to Scale — aplicação publicada](https://designed-to-scale.vercel.app/)
- [Dilum Sanjaya — portfólio oficial](https://dilum.dev/)
- [Dilum Sanjaya — perfil GitHub](https://github.com/dilums)
- [Post/resposta pública atribuída ao autor sobre abrir o código — espelho de X](https://www.nitter.cf/DilumSanjaya/status/2122373063560110320)

### Secundárias e comparativas

- [Auditoria independente do SVG isométrico, bundle e animações](https://lijianfei.com/post/designed-to-scale-isometric-svg-engine/)
- [System Design Labs — reconstrução comunitária que se declara inspirada no original](https://github.com/ravichow/system-design-labs)

**Data da inspeção direta do site:** 1º de dezembro de 2026.<br>
**Limite da inspeção:** a abertura direta do bundle compilado foi bloqueada pelo navegador nesta sessão; portanto, as conclusões sobre detalhes internos do código são identificadas como auditoria secundária ou inferência.
