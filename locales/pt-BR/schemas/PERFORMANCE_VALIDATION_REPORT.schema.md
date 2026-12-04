# Schema do relatório de validação de performance

## Objetivo

Estrutura canônica para o `docs/PERFORMANCE_VALIDATION_REPORT.md` condicional,
produzido por QA-Security para projetos web e visuais.

## Aplicabilidade

- Obrigatório para projetos com interfaces web ou outras interfaces visuais.
- Não aplicável a sistemas não visuais quando a dispensa e a superfície
  inspecionada estiverem registradas em `.ai/decisions.md` e no relatório de QA.

Para interfaces visuais não web, registre jornadas críticas, ambientes,
critérios de aceite específicos do projeto, medições, evidências, limitações e
decisão. Marque campos exclusivos de navegador como não aplicáveis com a
superfície inspecionada. Projetos mistos relatam as superfícies web e não web
separadamente; os requisitos web abaixo continuam aplicáveis às rotas web.

## Seções obrigatórias

- Escopo
- Build e ambiente
- Metas e orçamentos
- Resultados para mobile e desktop
- Revisão de jornada e acessibilidade
- Revisão de movimento (registre `Não aplicável` e a superfície inspecionada quando não houver movimento no escopo)
- Revisão de modelo interativo (condicional para simuladores interativos orientados por modelo; caso contrário, registre `Não aplicável` e a superfície inspecionada)
- Dados de campo
- Achados e exceções
- Decisão

## Campos obrigatórios dos resultados

Para superfícies web, todo resultado de rota/perfil deve identificar:

- rota ou template;
- perfil `mobile` ou `desktop`;
- ferramenta e versão;
- contagem de validade de cinco execuções ou exceção documentada;
- cada score válido e a mediana;
- LCP de laboratório, INP quando disponível, CLS, TBT, TTFB, FCP, Speed Index
  e elemento LCP;
- condições de cache, rede, CPU e dados;
- decisão e risco restante.

As evidências de campo também devem identificar, por rota/perfil quando
disponível:

- LCP p75, INP p75 e CLS p75;
- escopo da URL ou origem;
- período móvel e suficiência da amostra;
- fonte RUM ou CrUX e status quando os dados estiverem ausentes.

Quando houver movimento no escopo, a Revisão de movimento deve identificar
adicionalmente:

- rotas, estados e jornadas do usuário representativos;
- propósito aprovado e comportamento pretendido;
- resultados com movimento normal e reduzido;
- acesso por teclado/toque e diferenças responsivas;
- evidências visuais ou temporais, achados, responsável e acompanhamento.

Quando houver um simulador interativo orientado por modelo no escopo, a Revisão
de modelo interativo deve identificar adicionalmente:

- uso pretendido e impacto nas decisões, fidelidade e limitações;
- fontes de dados importantes, unidades, premissas e classificações de evidência;
- verificações numéricas independentes e resultados;
- consistência entre o estado do modelo, a geometria e os valores exibidos;
- evidências visuais ou temporais, discrepâncias não resolvidas, responsável e
  acompanhamento;
- achados sobre teclado/toque, movimento reduzido e controle do usuário, ou
  referência à Revisão de movimento quando ela já cobrir esses pontos;
- fonte e revisor da validação de domínio quando houver alegação de precisão no
  mundo real.

## Regras de validação

- Para superfícies web, resultados mobile e desktop são separados.
- Para superfícies web, a mediana do Performance score deve ser `>= 91` por rota/perfil crítico, salvo
  exceção aprovada pelo Tech Lead.
- Uma execução válida abaixo de `90` exige investigação e decisão.
- Dados CrUX/RUM ausentes são reportados como evidência insuficiente.
- Resultados automatizados de acessibilidade não substituem revisão manual.
- O relatório deve distinguir evidências `Observed` (observada), `Derived`
  (derivada), `Proposed` (proposta) e `Unverified` (não verificada).
- O relatório não deve alegar que uma rota ou score prova a performance da
  aplicação inteira.
