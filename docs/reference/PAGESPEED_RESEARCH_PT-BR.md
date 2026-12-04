# PageSpeed Insights e Lighthouse: guia de performance para o LF Engineering Framework

**Status:** estudo de referência em português, histórico e não normativo. Observações, links e versões refletem a data indicada no documento e podem mudar. Propostas, exemplos e prompts abaixo não são requisitos do Framework; prevalecem os artefatos canônicos e as instruções atuais do usuário.

**Integração:** [Avaliação LF](../evaluations/PAGESPEED_FOUNDATIONS_2026-12-02.md); política operacional em `knowledge/ENGINEERING_DESIGN_PERFORMANCE.md` e `protocols/PERFORMANCE_VALIDATION.md`.

**Finalidade:** servir como material de estudo e roteiro de trabalho para um agente que pesquisa, audita e aprimora aplicações web com foco em alto desempenho no PageSpeed Insights, em dispositivos móveis e desktop.

**Pesquisado em:** 2 de dezembro de 2026<br>
**Público:** agente de engenharia, desenvolvimento frontend, arquitetura e revisão técnica<br>
**Princípio central:** otimizar a experiência real e explicar cada mudança com evidências. Uma nota 100 é uma meta aspiracional de laboratório, não uma garantia de qualidade ou resultado constante.

---

## 1. Resumo executivo

O PageSpeed Insights (PSI) combina dois tipos de evidência:

1. **Dados de campo**, provenientes do Chrome User Experience Report (CrUX), que representam experiências reais de usuários elegíveis durante uma janela móvel de aproximadamente 28 dias.
2. **Dados de laboratório**, gerados pelo Lighthouse em uma execução controlada e simulada, que ajudam a reproduzir problemas e comparar mudanças.

Essas medições respondem a perguntas diferentes. O laboratório é útil para diagnóstico rápido e regressões; os dados de campo mostram como os usuários experimentam a página ao longo do tempo. Uma nota alta no laboratório não comprova, por si só, que os Core Web Vitals reais estão bons.

Para qualidade de experiência, acompanhe os três Core Web Vitals no percentil 75 (p75), separadamente em mobile e desktop:

| Métrica | O que representa | Faixa “Good” no p75 |
|---|---|---:|
| LCP | Velocidade de carregamento do maior conteúdo visível | até 2,5 s |
| INP | Resposta às interações durante a visita | até 200 ms |
| CLS | Estabilidade visual durante o carregamento e uso | até 0,1 |

Para perseguir uma nota Lighthouse próxima de 100:

- Comece com uma medição repetível e registre a versão do Lighthouse e o ambiente.
- Inspecione as métricas que compõem a nota e os elementos ou interações responsáveis.
- Corrija a causa raiz, em ordem de impacto, em vez de aplicar todas as sugestões indiscriminadamente.
- Teste rotas e modelos de página representativos em mobile e desktop.
- Acompanhe resultados de laboratório em CI e Core Web Vitals reais em produção.
- Preserve conteúdo, acessibilidade e funcionalidades. Não “melhore” a nota escondendo trabalho que o usuário precisa.

---

## 2. O que o PageSpeed Insights mede

### 2.1 Dados de campo

O relatório de campo usa CrUX, um conjunto agregado de experiências de navegação do Chrome. As métricas principais dos Core Web Vitals são avaliadas no p75: pelo menos 75% das experiências observadas precisam ficar dentro do limite “Good” para aquela métrica.

O PSI pode apresentar dados para a URL exata ou, quando não há amostra suficiente, recorrer aos dados da origem. Uma origem é definida pelo esquema, host e porta; seus dados agregados não representam necessariamente cada rota. Confira sempre se o relatório está falando da URL ou da origem; não atribua uma média do domínio a uma rota específica.

A ausência de dados não significa que a página seja rápida ou lenta. Pode indicar amostra insuficiente. CrUX também não oferece, sozinho, o detalhamento necessário para identificar a interação ou recurso específico que causou o problema. Para isso, complemente com telemetria própria de usuários reais (RUM).

**Referência:** [Sobre o PageSpeed Insights — documentação do Google](https://developers.google.com/speed/docs/insights/v5/about)

### 2.2 Dados de laboratório

A seção de laboratório executa Lighthouse em condições simuladas. O perfil mobile aplica restrições de dispositivo e rede; desktop usa outro perfil. O resultado pode variar por causa de:

- contenção de CPU ou rede na máquina de teste;
- conteúdo dinâmico, anúncios, experimentos ou personalização;
- diferenças de cache, localização, CDN e rota de rede;
- versão do Chrome/Lighthouse e configuração do teste;
- extensões, processos concorrentes ou alterações recentes no site.

Por isso, trate uma execução como uma amostra. Para comparar uma alteração, mantenha URL, ambiente, modo de teste e condições iguais. Uma rotina interna pode executar três a cinco vezes e comparar a mediana; isso é uma recomendação prática para reduzir ruído, não uma exigência oficial do Google.

### 2.3 Mobile e desktop são medições distintas

Execute e registre os dois modos. Uma página pode ser rápida no desktop e lenta em mobile devido a CPU mais limitada, rede mais lenta, imagens grandes, fontes, JavaScript excessivo ou renderização bloqueada. O teste mobile é especialmente útil para revelar custo de inicialização e trabalho na thread principal.

Não use a nota desktop como substituto da mobile, nem faça otimizações exclusivamente para o ambiente simulado. Compare também os Core Web Vitals de campo segmentados por tipo de dispositivo.

---

## 3. Nota Lighthouse: como interpretar sem perseguir o número errado

A nota Performance é um composto das métricas de laboratório do Lighthouse. Diagnósticos, oportunidades e insights ajudam a localizar causas, mas não são, cada um, pontos diretos adicionados à nota. Uma oportunidade só altera a nota se a correção melhorar uma métrica pontuada.

A documentação de pontuação do Lighthouse descreve uma curva baseada em distribuições observadas na web. O resultado não cresce de forma linear: uma pequena melhora em uma região da curva pode valer mais ou menos pontos que a mesma melhora em outra região.

A documentação consultada lista, para Lighthouse 10, os seguintes pesos:

| Métrica de laboratório | Peso documentado para Lighthouse 10 |
|---|---:|
| FCP | 10% |
| Speed Index | 10% |
| LCP | 25% |
| TBT | 30% |
| CLS | 25% |

**Cuidado com a versão:** o PSI atual pode executar uma versão diferente. O Lighthouse 13 reorganizou auditorias de performance em “insights”, sem alterar a forma de calcular a nota nessa mudança. Não fixe pesos, nomes de auditorias ou IDs de auditoria no LF Engineering Framework sem verificar a versão usada pelo relatório e pela CI.

O Lighthouse considera 90 ou mais uma pontuação boa. A própria documentação explica que 100 é muito difícil de alcançar e não é esperado como resultado normal. A nota pode oscilar mesmo sem alteração de código. Use 100 como alvo aspiracional em páginas e condições controláveis; use estabilidade e Core Web Vitals reais como critérios de qualidade.

**Referências:**

- [Como a pontuação de performance do Lighthouse funciona](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring)
- [Lighthouse 13: notas de versão](https://developer.chrome.com/blog/lighthouse-13-0/)
- [Migração do Lighthouse para Insights](https://developer.chrome.com/blog/moving-lighthouse-to-insights)

### 3.1 INP e TBT não são a mesma métrica

INP é um Core Web Vital medido em experiências reais ou em ferramentas que capturam interações. TBT (Total Blocking Time) é uma métrica de laboratório, usada pelo Lighthouse e relacionada ao bloqueio da thread principal. Reduzir TBT costuma ajudar a investigar condições que também afetam INP, mas não prova que o INP de campo está bom.

Para pontuação de laboratório, examine as métricas que a versão atual do Lighthouse pontua. Para qualidade de interação real, acompanhe INP no p75 e investigue interações lentas com DevTools e RUM.

---

## 4. Fluxo de medição e diagnóstico

Siga esta ordem para cada página ou modelo de página:

1. **Escolha URLs representativas.** Inclua página inicial, páginas de conteúdo, rotas de produto/conversão e estados de navegação relevantes. Em uma SPA, examine rotas e navegações internas, não apenas o carregamento inicial.
2. **Registre o relatório de campo.** Anote se os dados são da URL ou da origem, a janela temporal e os resultados p75 de mobile e desktop.
3. **Execute PSI em mobile e desktop.** Registre nota Performance, versão/ambiente quando exibidos, métricas de laboratório, elemento LCP, problemas de layout e principais insights.
4. **Reproduza no DevTools.** Use o painel Performance para capturar carregamento e interações. Examine a waterfall de Network, a thread principal, tarefas longas, renderizações e mudanças de layout.
5. **Formule uma hipótese verificável.** Exemplo: “o recurso LCP é descoberto depois do CSS porque só aparece como imagem de fundo”; evite “a página precisa de mais otimização”.
6. **Faça uma mudança por classe de problema.** Isso ajuda a entender qual alteração produziu o efeito e evita regressões difíceis de atribuir.
7. **Repita a medição sob condições equivalentes.** Compare várias execuções e inspecione se o ganho veio da métrica alvo.
8. **Acompanhe em produção.** Observe CrUX e, quando necessário, RUM. Dados de campo levam tempo para refletir uma mudança porque usam uma janela móvel.
9. **Adicione proteção contra regressões.** Use Lighthouse CI e orçamentos de performance calibrados a partir de uma linha de base real.

**Ferramentas oficiais:**

- [PageSpeed Insights](https://pagespeed.web.dev/)
- [Visão geral do painel Performance do Chrome DevTools](https://developer.chrome.com/docs/devtools/performance/overview)
- [Ferramentas para medir Web Vitals](https://web.dev/articles/vitals-tools)
- [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci)

### 4.1 Modelo de registro de uma execução

~~~text
Data e hora:
URL e rota:
Commit/build:
Modo: mobile ou desktop
Fonte do dado de campo: URL, origem ou indisponível
Janela dos dados de campo:
Lighthouse/Chrome:
Nota Performance:
FCP:
LCP:
TBT:
CLS:
Speed Index:
INP de campo (se disponível):
Elemento LCP e URL do recurso:
Principal causa observada:
Hipótese:
Alteração aplicada:
Resultado antes/depois:
Efeito colateral ou risco:
Próxima ação:
~~~

---

## 5. Estratégias de otimização por métrica

### 5.1 LCP: entregue cedo o maior conteúdo visível

O LCP depende de várias partes. Investigue o caminho entre resposta inicial do servidor e a pintura do elemento LCP:

1. **TTFB:** tempo até o primeiro byte. É uma métrica diagnóstica, não um Core Web Vital, mas um TTFB alto consome o orçamento disponível para LCP.
2. **Atraso para descobrir o recurso:** tempo até o navegador descobrir a imagem, texto ou fonte relevante.
3. **Duração de carregamento do recurso:** tempo para transferir o recurso.
4. **Atraso de renderização:** tempo entre o recurso estar disponível e o elemento ser pintado.

Ações recomendadas:

- Identifique o elemento LCP real no PSI ou DevTools. Não presuma que seja sempre a imagem principal.
- Garanta que o recurso LCP seja descoberto cedo no HTML inicial. Uma imagem que só aparece depois de JavaScript ou em uma regra CSS de fundo pode ser descoberta tarde.
- Se o recurso crítico não puder ser descoberto cedo por outro meio, avalie preload específico. Faça preload apenas do recurso necessário; preloads concorrentes podem disputar banda.
- Use alta prioridade de busca para a imagem que realmente tende a ser LCP, quando apropriado. Evite marcar várias imagens como alta prioridade.
- Não aplique lazy loading à imagem LCP ou a conteúdo que aparece imediatamente na primeira tela.
- Comprima e dimensione imagens para o espaço renderizado. Use os atributos **srcset** e **sizes** ou o elemento **picture** para servir variantes adequadas à largura e densidade do dispositivo.
- Considere AVIF ou WebP quando a compatibilidade e a cadeia de entrega do produto permitirem; mantenha fallback adequado.
- Reduza TTFB com cache, CDN próximo aos usuários, menos redirecionamentos, respostas mais leves e trabalho de servidor eficiente.
- Evite CSS e JavaScript que bloqueiam a pintura inicial. Entregue o CSS crítico necessário e adie código não essencial.
- Para páginas cujo LCP é texto, investigue carregamento e renderização de fontes, CSS, hidratação e conteúdo gerado no cliente.

**Regra útil:** lazy-load recursos abaixo da dobra; não use lazy loading como configuração universal para toda imagem.

**Referências:**

- [Otimizar LCP](https://web.dev/articles/optimize-lcp)
- [Prioridade de busca de recursos](https://web.dev/articles/fetch-priority)
- [Lazy loading de imagens no navegador](https://web.dev/articles/browser-level-image-lazy-loading)
- [Otimização de imagens](https://web.dev/learn/performance/image-performance)
- [Escolher o formato de imagem correto](https://web.dev/articles/choose-the-right-image-format)

### 5.2 INP: mantenha as interações responsivas

INP resume a latência das interações elegíveis ao longo da visita. Uma interação pode ficar lenta por atraso antes do processamento, trabalho excessivo no callback ou demora para apresentar o próximo quadro. No laboratório, tarefas longas e TBT ajudam a encontrar bloqueios, mas o diagnóstico precisa considerar interações reais.

Ações recomendadas:

- Use RUM com a biblioteca **web-vitals** ou instrumentação equivalente para descobrir quais interações e rotas têm INP alto.
- Reproduza o caso com o painel Performance. Observe o tempo antes do handler, o trabalho do handler e a apresentação visual posterior.
- Reduza JavaScript inicial que não é necessário para a primeira interação. Divida por rota ou recurso e carregue módulos sob demanda quando isso não atrasar o fluxo do usuário.
- Remova código morto e dependências redundantes; confira o tamanho e o custo de execução, não apenas o peso transferido.
- Divida tarefas longas em partes menores e ceda tempo à thread principal quando a operação puder ser pausada. Use workers para trabalho de CPU que possa sair da thread principal e não dependa do DOM.
- Reduza trabalho síncrono em handlers. Atualize a interface rapidamente e mova cálculo pesado para etapas adequadas sem mascarar uma resposta atrasada.
- Diminua renderizações, cálculos de estilo e layouts desnecessários. Evite alternar repetidamente leituras e escritas de layout.
- Avalie a complexidade do DOM e o número de componentes atualizados por interação.
- Audite scripts de terceiros: analytics, chat, publicidade, mapas e widgets podem consumir CPU. Carregue-os com a prioridade apropriada e depois do conteúdo crítico quando a função do produto permitir.
- Para embeds pesados, avalie uma prévia leve que só carrega o iframe completo quando o usuário solicita ou se aproxima dele; reserve espaço para evitar CLS.
- Teste em hardware móvel representativo e em rotas com hidratação ou transições de SPA.

**Referências:**

- [Otimizar INP](https://web.dev/articles/optimize-inp)
- [Encontrar interações lentas em campo](https://web.dev/articles/find-slow-interactions-in-the-field)
- [Tarefas longas](https://web.dev/articles/optimize-long-tasks)
- [Dividir JavaScript por necessidade](https://web.dev/learn/performance/code-split-javascript)
- [Trabalho fora da thread principal](https://web.dev/articles/off-main-thread)
- [Tamanho do DOM e interatividade](https://web.dev/articles/dom-size-and-interactivity)
- [Scripts de terceiros](https://web.dev/articles/optimizing-content-efficiency-loading-third-party-javascript)

### 5.3 CLS: mantenha a página visualmente estável

CLS registra mudanças inesperadas de layout. Não basta evitar deslocamentos no carregamento inicial; observe também conteúdo que chega mais tarde e mudanças durante a interação.

Ações recomendadas:

- Declare largura e altura para imagens e vídeos ou reserve proporção com **aspect-ratio**.
- Reserve espaço para anúncios, embeds, banners, imagens e conteúdo carregado de forma assíncrona.
- Não insira conteúdo novo acima do conteúdo que o usuário está lendo, a menos que seja resposta direta a uma ação e o deslocamento seja esperado.
- Investigue fontes web: uma fonte substituta com métricas diferentes pode deslocar texto quando a fonte final chega. Ajuste fontes substitutas e métricas quando apropriado; use preload apenas para fonte realmente crítica.
- Evite animações que alterem propriedades que acionam layout. Para movimento visual, prefira **transform** e **opacity**, e confirme o custo com DevTools.
- Confira tanto a página inicial quanto fluxos após interação, banners e estados de consentimento.

**Referências:**

- [Otimizar CLS](https://web.dev/articles/optimize-cls)
- [Otimizar fontes web](https://web.dev/learn/performance/optimize-web-fonts)
- [Guia de animações para web](https://web.dev/articles/animations-guide)

### 5.4 FCP, Speed Index e caminho crítico

FCP e Speed Index também podem afetar a nota de laboratório, dependendo da versão e dos pesos atuais. Para que o usuário veja conteúdo mais cedo:

- Reduza respostas lentas, redirecionamentos e recursos bloqueadores no caminho crítico.
- Evite CSS global excessivo e JavaScript síncrono desnecessário no início.
- Carregue cedo o que é realmente crítico e adie o restante.
- Use preload e preconnect com propósito comprovado. Cada hint pode competir por conexões, banda ou prioridades; não acrescente hints em massa.
- Sirva CSS, JavaScript e fontes de forma eficiente, com cache e compressão adequados.
- Valide no waterfall se a prioridade ou a ordem de carregamento realmente mudou.

**Referências:**

- [Entender o caminho crítico](https://web.dev/learn/performance/understanding-the-critical-path)
- [Otimizar o carregamento de recursos](https://web.dev/learn/performance/optimize-resource-loading)
- [Resource hints](https://web.dev/learn/performance/resource-hints)

### 5.5 TTFB, cache e CDN

Um backend ou origem lenta pode limitar o LCP antes que as otimizações de frontend tenham chance de ajudar. Analise TTFB por região e rota, e identifique se o atraso está no servidor, na rede, em redirecionamentos ou em cache.

- Use CDN e cache de borda para conteúdo estático ou respostas que possam ser armazenadas com segurança.
- Comprima recursos textuais com Brotli ou Gzip conforme a infraestrutura oferecer.
- Use nomes de arquivo versionados/hash para assets imutáveis e políticas de cache longas para esses assets.
- Configure a política de HTML separadamente; páginas HTML que precisam refletir atualizações podem exigir revalidação.
- Inspecione o hit ratio do cache e cabeçalhos reais, não apenas a configuração declarada.
- Não armazene dados personalizados ou sensíveis em cache compartilhado sem uma política correta.
- Reduza trabalho de banco e servidor na rota crítica quando a evidência apontar para essa causa.

Não existe uma receita universal de backend. Meça TTFB e a waterfall na geografia e infraestrutura dos usuários do produto.

**Referências:**

- [Otimizar TTFB](https://web.dev/articles/optimize-ttfb)
- [Redes de distribuição de conteúdo (CDNs)](https://web.dev/articles/content-delivery-networks)
- [Cache HTTP](https://web.dev/articles/http-cache)

---

## 6. Imagens, fontes, animações e conteúdo de terceiros

### Imagens

- Gere variantes de tamanho coerentes com os breakpoints e o espaço real de renderização.
- Use **srcset** e **sizes** para permitir que o navegador escolha a variante.
- Use formatos modernos quando o pipeline de imagem e os navegadores-alvo permitirem.
- Evite servir imagem muito maior que o elemento visível.
- Faça lazy loading somente para imagens fora da primeira tela; verifique o elemento LCP.
- Declare dimensões ou proporção para reservar espaço.
- Confira os bytes realmente transferidos na aba Network.

### Fontes

- Sirva formatos modernos, como WOFF2, quando adequados aos navegadores suportados.
- Limite pesos e famílias aos que a interface usa.
- Faça preload somente de fontes críticas usadas acima da dobra e confirme que a prioridade ajuda.
- Defina estratégia de **font-display** e fonte substituta que reduza flashes ou deslocamentos.
- Subconjuntos podem reduzir transferência quando a configuração de idiomas e caracteres for bem controlada.

### Animações

As animações podem melhorar percepção e clareza, mas também podem provocar trabalho excessivo de pintura ou layout.

- Prefira animar **transform** e **opacity** quando o efeito visual permitir.
- Evite animar propriedades que forçam recálculo de layout ou pintura em cada quadro.
- Use o painel Performance para localizar frames perdidos e custo de pintura.
- Reduza movimento quando solicitado por **prefers-reduced-motion**.
- Não execute loops decorativos de alto custo em mobile sem benefício claro.
- A promoção de camada e o uso do compositor não são garantidos para qualquer animação; confirme o comportamento no navegador.

### Conteúdo de terceiros e embeds

- Inventarie scripts por fornecedor e finalidade.
- Verifique transferência, execução e impacto em LCP/INP/CLS.
- Carregue de forma assíncrona ou depois do conteúdo crítico quando isso preservar a função.
- Use uma fachada leve para embeds caros quando o fluxo de produto permitir.
- Reserve o espaço de embeds e widgets antes que carreguem.
- Remover um script pode quebrar medição, suporte, pagamentos ou conformidade; confirme a função e valide o fluxo antes de alterar.

---

## 7. Checklist de auditoria

### Antes de alterar o código

- [ ] Selecionar URLs e fluxos representativos.
- [ ] Distinguir dados de campo da URL e da origem.
- [ ] Registrar mobile e desktop separadamente.
- [ ] Registrar versão e ambiente de Lighthouse.
- [ ] Identificar elemento LCP, recurso e waterfall.
- [ ] Identificar interações lentas em RUM ou DevTools.
- [ ] Encontrar mudanças de layout em carregamento e interação.
- [ ] Anotar dependências, scripts e embeds de terceiros.
- [ ] Salvar linha de base com commit/build e horário.

### Durante a implementação

- [ ] Corrigir causas raiz identificadas, não métricas isoladas.
- [ ] Preservar conteúdo, acessibilidade, analytics necessários e fluxos críticos.
- [ ] Evitar preload em excesso e prioridades concorrentes.
- [ ] Evitar lazy loading do recurso LCP.
- [ ] Reservar dimensões para mídia, anúncios e embeds.
- [ ] Conferir impacto em rotas e breakpoints relevantes.
- [ ] Medir cada grupo de mudanças no mesmo modo e ambiente.

### Depois da implementação

- [ ] Repetir PSI em mobile e desktop.
- [ ] Comparar a mediana de execuções com a linha de base.
- [ ] Conferir a métrica que a hipótese deveria melhorar.
- [ ] Revisar se outra métrica piorou.
- [ ] Verificar console, navegação, conteúdo e interações principais.
- [ ] Adicionar ou ajustar orçamentos em Lighthouse CI com base em dados medidos.
- [ ] Observar CrUX/RUM em produção e reavaliar após a janela de dados avançar.
- [ ] Registrar decisão, evidência, resultado e riscos restantes.

---

## 8. Metas e orçamentos de performance

Defina objetivos em camadas:

1. **Qualidade de campo:** LCP ≤ 2,5 s, INP ≤ 200 ms e CLS ≤ 0,1 no p75, avaliados por dispositivo e, se possível, por rota.
2. **Laboratório:** estabelecer uma linha de base repetível por modelo de página e evitar regressões nas métricas pontuadas.
3. **Nota PSI/Lighthouse:** buscar pelo menos 90 como boa faixa inicial; depois trabalhar em direção a 95+ e, quando as condições permitirem, próximo de 100.
4. **Orçamento do produto:** definir limites de bytes, JavaScript inicial, imagens críticas, terceiros e tempo de execução com base no baseline, nas rotas e nos usuários reais.

Não imponha o mesmo orçamento universal a todo projeto. Calibre os limites observando a distribuição atual, a infraestrutura e a função da página. Mantenha espaço para evolução e use CI para detectar regressões antes que cheguem à produção.

A nota não deve ser o único gate. Um site pode ter uma nota alta e ainda apresentar interações lentas em campo, enquanto uma pequena oscilação do laboratório pode não representar regressão real. Combine sinais de laboratório com Core Web Vitals de produção.

---

## 9. Como incorporar ao LF Engineering Framework

O agente deve tratar performance como parte do ciclo de engenharia e documentar as decisões no formato que o LF Engineering Framework já utiliza. Não presuma nomes de camadas, artefatos, etapas ou comandos internos sem consultar a documentação existente do framework.

### Fluxo sugerido para o agente

1. **Contextualizar:** entender objetivo do produto, usuários, rotas críticas, stack, arquitetura e restrições do projeto.
2. **Buscar evidências:** consultar PSI, DevTools, código, build, RUM e configuração de entrega. Separar observação de hipótese.
3. **Priorizar:** ordenar causas por impacto provável no usuário, confiança da evidência, alcance das rotas e custo/risco da correção.
4. **Propor:** descrever a causa, a mudança mínima, métricas afetadas, risco funcional e forma de verificação.
5. **Implementar:** respeitar padrões e decisões do repositório e do framework; manter escopo pequeno e rastreável.
6. **Verificar:** repetir a medição equivalente, conferir funcionalidade e registrar antes/depois.
7. **Aprender:** incorporar o resultado e as limitações ao conhecimento reutilizável do framework.

### Formato de saída recomendado por achado

| Campo | Conteúdo esperado |
|---|---|
| Sintoma | O que o relatório ou usuário observa |
| Evidência | Métrica, rota, dispositivo, trace ou trecho de código |
| Causa provável | Explicação vinculada à evidência, com grau de confiança |
| Mudança proposta | Ação concreta e escopo |
| Benefício esperado | Métrica e experiência que podem melhorar |
| Risco/efeito colateral | Função, compatibilidade, acessibilidade ou métrica que pode piorar |
| Verificação | Mesmo URL, ambiente, modo e métricas para comparar |
| Resultado | Medição real após a mudança |
| Fonte | Documentação técnica que sustenta a recomendação |

### Regras de qualidade para o agente

- Dê preferência à documentação primária do Google, web.dev, Chrome DevTools e aos repositórios oficiais.
- Registre a data de consulta e a versão do Lighthouse usada.
- Separe fato documentado, observação do repositório, inferência e recomendação.
- Não invente ganhos numéricos antes de medir.
- Não conclua que “a página está otimizada” por causa de uma única nota.
- Não elimine conteúdo ou funcionalidade apenas para reduzir bytes ou melhorar a pontuação.
- Não aplique uma correção global quando o problema está restrito a uma rota sem validar as outras.
- Considere acessibilidade, preferências de movimento e experiência em dispositivos reais.
- Quando a documentação ou ferramenta tiver mudado, consulte a versão atual antes de codificar regras no framework.

---

## 10. Prompt pronto para encaminhar ao agente

~~~text
Objetivo
Estude e aplique boas práticas de performance web para elevar as notas do PageSpeed Insights em mobile e desktop, mantendo ou melhorando a experiência real dos usuários e os Core Web Vitals. Use este material como ponto de partida e integre os aprendizados ao LF Engineering Framework conforme a documentação já existente.

Instruções
1. Antes de sugerir código, examine o repositório, a arquitetura, a stack, os fluxos críticos e as convenções do LF Engineering Framework.
2. Pesquise a documentação oficial atual do PageSpeed Insights, Lighthouse, web.dev, Chrome DevTools e Lighthouse CI. Priorize fontes primárias; registre URLs e data de consulta.
3. Explique a diferença entre dados de laboratório e dados de campo. Verifique se o PSI está mostrando dados da URL ou da origem.
4. Meça as páginas representativas em mobile e desktop. Registre a versão do Lighthouse, métricas, elemento LCP, insights e condições relevantes.
5. Diagnostique LCP, INP/TBT, CLS, TTFB, imagens, fontes, JavaScript, CSS, animações e terceiros, mas priorize somente causas apoiadas por evidências do projeto.
6. Para cada achado, informe sintoma, evidência, causa provável, confiança, mudança proposta, benefício esperado, risco e verificação.
7. Não prometa uma nota 100 nem invente ganhos previstos. Uma nota 90+ é considerada boa pelo Lighthouse; 100 é uma meta aspiracional e variável. Priorize também LCP ≤ 2,5 s, INP ≤ 200 ms e CLS ≤ 0,1 no p75 do campo.
8. Faça mudanças pequenas e coerentes com o projeto. Preserve conteúdo, acessibilidade, funcionamento, analytics necessário e preferências de movimento.
9. Após cada grupo de mudanças, compare antes/depois em condições equivalentes. Investigue regressões em outras métricas e rotas.
10. Proponha orçamentos de performance e integração com Lighthouse CI somente depois de estabelecer uma linha de base real.

Entregáveis
- Resumo executivo do estado atual.
- Tabela de medições por URL e modo.
- Diagnóstico priorizado com fontes.
- Plano de correções com riscos e verificações.
- Mudanças implementadas ou instruções concretas, conforme o escopo autorizado.
- Resultados antes/depois, limitações e pontos que dependem de dados de campo.
- Sugestões específicas para transformar o aprendizado em uma prática reutilizável do LF Engineering Framework.

Critério de conclusão
O trabalho só está concluído quando houver medições comparáveis, explicação das causas, validação funcional e um registro claro do que melhorou, do que não mudou e do que ainda precisa ser observado em produção.
~~~

---

## 11. Referências para estudo

### PSI, Lighthouse e pontuação

- [PageSpeed Insights — ferramenta](https://pagespeed.web.dev/)
- [Sobre o PageSpeed Insights — Google](https://developers.google.com/speed/docs/insights/v5/about)
- [Pontuação de performance do Lighthouse — Chrome for Developers](https://developer.chrome.com/docs/lighthouse/performance/performance-scoring)
- [Lighthouse 13 — notas de versão](https://developer.chrome.com/blog/lighthouse-13-0/)
- [Lighthouse Insights — contexto da migração](https://developer.chrome.com/blog/moving-lighthouse-to-insights)
- [Lighthouse CI — projeto oficial](https://github.com/GoogleChrome/lighthouse-ci)

### Core Web Vitals e medição

- [Web Vitals — visão geral e limites](https://web.dev/articles/vitals)
- [Ferramentas de Web Vitals](https://web.dev/articles/vitals-tools)
- [Painel Performance do Chrome DevTools](https://developer.chrome.com/docs/devtools/performance/overview)
- [Medição de Web Vitals para começar](https://web.dev/articles/vitals-measurement-getting-started)

### LCP, carregamento, imagens e servidor

- [Otimizar LCP](https://web.dev/articles/optimize-lcp)
- [Prioridade de busca](https://web.dev/articles/fetch-priority)
- [Performance de imagens](https://web.dev/learn/performance/image-performance)
- [Formatos de imagem](https://web.dev/articles/choose-the-right-image-format)
- [Lazy loading no navegador](https://web.dev/articles/browser-level-image-lazy-loading)
- [Otimizar TTFB](https://web.dev/articles/optimize-ttfb)
- [CDNs](https://web.dev/articles/content-delivery-networks)
- [Cache HTTP](https://web.dev/articles/http-cache)
- [Caminho crítico](https://web.dev/learn/performance/understanding-the-critical-path)
- [Carregamento de recursos](https://web.dev/learn/performance/optimize-resource-loading)
- [Resource hints](https://web.dev/learn/performance/resource-hints)

### Interatividade, JavaScript e terceiros

- [Otimizar INP](https://web.dev/articles/optimize-inp)
- [Interações lentas em campo](https://web.dev/articles/find-slow-interactions-in-the-field)
- [Tarefas longas](https://web.dev/articles/optimize-long-tasks)
- [Code splitting de JavaScript](https://web.dev/learn/performance/code-split-javascript)
- [Trabalho fora da thread principal](https://web.dev/articles/off-main-thread)
- [Tamanho do DOM e interatividade](https://web.dev/articles/dom-size-and-interactivity)
- [JavaScript de terceiros](https://web.dev/articles/optimizing-content-efficiency-loading-third-party-javascript)

### Layout, fontes e animações

- [Otimizar CLS](https://web.dev/articles/optimize-cls)
- [Fontes web e performance](https://web.dev/learn/performance/optimize-web-fonts)
- [Guia de animações](https://web.dev/articles/animations-guide)
- [Boas práticas para embeds](https://web.dev/articles/embed-best-practices)

---

## 12. Síntese final

O caminho para resultados próximos de 100 é sistemático: medir em condições comparáveis, localizar a causa, corrigir o gargalo de maior impacto, validar a experiência e acompanhar dados reais após a publicação. A nota ajuda a orientar o trabalho; os Core Web Vitals e os fluxos que os usuários conseguem concluir mostram se a otimização foi bem-sucedida.

Este documento deve ser atualizado quando PSI, Lighthouse, CrUX ou a documentação de Web Vitals mudar. Antes de transformar pesos, limites de auditoria ou nomes de insights em regras permanentes do LF Engineering Framework, confirme a versão oficial vigente.
