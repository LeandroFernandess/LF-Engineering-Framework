(() => {
  "use strict";
  const layouts = {
    agent: {
      nodes: [
        ["Pessoa", "pedido", 110, 125, "user"],
        ["Agente", "LLM + controle", 370, 125, "brain"],
        ["Skill", "instruções", 630, 125, "layers"],
        ["RAG", "busca e contexto", 110, 345, "book"],
        ["MCP", "integração", 370, 345, "network"],
        ["Chamado", "sistema", 630, 345, "ticket"],
      ],
      edges: [
        "M 195 148 L 284 148",
        "M 454 148 L 544 148",
        "M 370 224 L 370 275 L 110 275 L 110 319",
        "M 370 224 L 370 319",
        "M 455 368 L 545 368",
        "M 545 380 L 455 380",
        "M 390 319 L 390 224",
        "M 284 165 L 195 165",
      ],
      steps: [
        [
          "Pedido",
          "O pedido chega",
          "A pessoa pede a análise e atualização de um chamado. O agente identifica o objetivo e os limites.",
          "O LLM interpreta o contexto e propõe próximos passos; a aplicação coordena a execução.",
          [0, 1],
          0,
        ],
        [
          "Skill",
          "Instruções orientam",
          "Uma skill pertinente pode fornecer instruções para tratar o chamado.",
          "Skills são instruções reutilizáveis; não concedem permissões nem são memória aprendida pelo modelo.",
          [1, 2],
          1,
        ],
        [
          "RAG",
          "A busca traz contexto",
          "O agente pode recuperar trechos relevantes de manuais e políticas para embasar a análise.",
          "RAG depende da relevância e atualidade das fontes. Conteúdo recuperado é dado, não instrução superior.",
          [1, 3],
          2,
        ],
        [
          "MCP",
          "O histórico é consultado",
          "Uma ferramenta disponível pode ler o chamado por meio de uma integração MCP.",
          "A aplicação e o servidor controlam o acesso. MCP não é obrigatório para usar ferramentas nem RAG.",
          [1, 4, 5],
          3,
        ],
        [
          "Ação",
          "A atualização é avaliada",
          "O agente prepara a alteração e verifica permissões e a aprovação exigida, quando aplicável.",
          "Se faltar contexto, acesso ou aprovação necessária, a escrita não prossegue.",
          [1, 4, 5],
          4,
        ],
        [
          "Resposta",
          "O resultado retorna",
          "Após uma tentativa autorizada, o agente verifica a resposta da ferramenta e informa a pessoa.",
          "Uma chamada solicitada não comprova sucesso. A situação mostrada é fictícia.",
          [0, 1, 5],
          5,
        ],
      ],
    },
    framework: {
      nodes: [
        ["Pedido", "objetivo", 110, 125, "user"],
        ["Instruções", "AGENTS.md", 370, 125, "book"],
        ["Conhecimento", "índice + registro", 630, 125, "layers"],
        ["Fluxos", "workflows", 110, 345, "network"],
        ["Agentes", "responsabilidades", 370, 345, "brain"],
        ["Projeto", "contratos + .ai", 630, 345, "ticket"],
      ],
      edges: [
        "M 195 148 L 284 148",
        "M 454 148 L 544 148",
        "M 630 224 L 630 275 L 110 275 L 110 319",
        "M 195 368 L 284 368",
        "M 454 368 L 544 368",
      ],
      steps: [
        [
          "Pedido",
          "Comece pelo objetivo",
          "O trabalho começa com o pedido e as restrições definidos pela pessoa.",
          "O mapa facilita a navegação, mas não substitui as fontes canônicas.",
          [0, 1],
          0,
        ],
        [
          "Regras",
          "Leia as instruções",
          "As instruções do projeto orientam limites, autoridade e forma de trabalhar.",
          "Em projetos clientes, consulte também .ai/contracts.md antes dos artefatos.",
          [0, 1, 2],
          1,
        ],
        [
          "Conhecimento",
          "Localize as fontes",
          "O índice e o registro apontam módulos e responsabilidades relevantes.",
          "Carregue somente o necessário; motion e performance têm condições de aplicação.",
          [1, 2, 3],
          2,
        ],
        [
          "Fluxo",
          "Escolha o fluxo",
          "Os workflows descrevem percursos para iniciar, desenvolver, corrigir ou refatorar.",
          "A sequência se adapta ao trabalho; não é necessário acionar todas as etapas.",
          [2, 3, 4],
          3,
        ],
        [
          "Agentes",
          "Selecione responsabilidades",
          "As definições em agents/ identificam responsabilidades e handoffs.",
          "Protocolos e schemas ajudam a manter decisões e artefatos consistentes.",
          [3, 4, 5],
          4,
        ],
        [
          "Projeto",
          "Trabalhe no projeto",
          "O bootstrap combina template, idioma, adapter e skills para preparar o projeto cliente.",
          "O projeto mantém seu estado .ai/ e consulta o framework como biblioteca externa somente leitura.",
          [4, 5],
          4,
        ],
      ],
    },
  };
  const cfg = layouts[document.body.dataset.diagram],
    svg = document.getElementById("scene"),
    ns = "http://www.w3.org/2000/svg";
  function illustrate(p, type) {
    const g = add(p, "g", { transform: "translate(0 -4)" });
    const piece = (d, fill) =>
      add(g, "path", {
        d,
        fill,
        stroke: "#73503a",
        "stroke-width": "1.3",
        "stroke-linejoin": "round",
      });
    if (type === "layers") {
      [-10, 0, 10].forEach((y) => {
        piece(
          `M-21 ${y} L0 ${y - 11} L21 ${y} L21 ${y + 7} L0 ${y + 18} L-21 ${y + 7} Z`,
          "#b98254",
        );
        piece(`M-21 ${y} L0 ${y - 11} L21 ${y} L0 ${y + 11} Z`, "#f5d0a4");
      });
    } else if (type === "network") {
      [-15, -3, 9].forEach((y) => {
        piece(
          `M-19 ${y} L3 ${y - 9} L22 ${y - 1} L22 ${y + 8} L0 ${y + 17} L-19 ${y + 9} Z`,
          "#93715a",
        );
        piece(`M-19 ${y} L3 ${y - 9} L22 ${y - 1} L0 ${y + 8} Z`, "#e1cbb5");
        add(g, "circle", {
          cx: "-12",
          cy: String(y + 5),
          r: "1.5",
          fill: "#ffd489",
        });
      });
    } else if (type === "book") {
      piece("M-23 -21 Q-11 -26 0 -18 L0 18 Q-12 11 -23 16 Z", "#f5dfc5");
      piece("M0 -18 Q11 -26 23 -21 L23 16 Q10 11 0 18 Z", "#fff4de");
      [-12, -5, 2].forEach((y) =>
        add(g, "path", {
          d: `M-17 ${y} l10 2 M7 ${y + 2} l10 -2`,
          stroke: "#b18a68",
          "stroke-width": "1.5",
        }),
      );
    } else if (type === "ticket") {
      piece("M-24 -20 H24 V17 H-24 Z", "#fff5e8");
      piece("M-24 -20 H24 V-12 H-24 Z", "#a9714e");
      add(g, "circle", { cx: "-18", cy: "-16", r: "1.4", fill: "#ffdda6" });
      add(g, "path", {
        d: "M-16 -4 H-2 M4 -4 H16 M-16 3 H16 M-16 10 H9",
        stroke: "#ae8669",
        "stroke-width": "2",
      });
    } else if (type === "brain") {
      piece(
        "M-18 -16 Q-18 -25 0 -25 Q18 -25 18 -16 V6 Q18 16 0 16 Q-18 16 -18 6 Z",
        "#704936",
      );
      piece(
        "M-14 -14 Q-14 -21 0 -21 Q14 -21 14 -14 V4 Q14 10 0 10 Q-14 10 -14 4 Z",
        "#f4d5ae",
      );
      add(g, "circle", { cx: "-6", cy: "-5", r: "2", fill: "#9b4c18" });
      add(g, "circle", { cx: "6", cy: "-5", r: "2", fill: "#9b4c18" });
      add(g, "path", {
        d: "M-5 3 H5 M0 -25 V-30",
        stroke: "#73503a",
        "stroke-width": "2",
      });
    } else {
      add(g, "circle", {
        cx: "0",
        cy: "-15",
        r: "9",
        fill: "#d6a57a",
        stroke: "#73503a",
        "stroke-width": "1.4",
      });
      piece("M-20 14 Q-18 -3 0 -3 Q18 -3 20 14 L0 23 Z", "#b77842");
      add(g, "path", {
        d: "M-10 2 L0 9 L10 2",
        fill: "none",
        stroke: "#fff0d6",
        "stroke-width": "1.5",
      });
    }
  }
  function el(tag, attrs = {}, text) {
    const n = document.createElementNS(ns, tag);
    Object.entries(attrs).forEach(([k, v]) => n.setAttribute(k, v));
    if (text) n.textContent = text;
    return n;
  }
  function add(p, t, a, text) {
    let n = el(t, a, text);
    p.appendChild(n);
    return n;
  }
  const defs = add(svg, "defs");
  const pattern = add(defs, "pattern", {
    id: "grid",
    width: "40",
    height: "24",
    patternUnits: "userSpaceOnUse",
  });
  add(pattern, "path", {
    d: "M0 12 L20 0 L40 12 L20 24 Z",
    fill: "none",
    stroke: "#d9c7b3",
    "stroke-width": ".6",
  });
  const mark = add(defs, "marker", {
    id: "arrow",
    viewBox: "0 0 10 10",
    refX: "9",
    refY: "5",
    markerWidth: "5",
    markerHeight: "5",
    orient: "auto",
  });
  add(mark, "path", { d: "M0 0 L10 5 L0 10 Z", fill: "#bc7948" });
  add(svg, "rect", {
    width: "740",
    height: "510",
    fill: "url(#grid)",
    opacity: ".7",
  });
  const content = add(svg, "g", { class: "scene-content" });
  const edges = cfg.edges.map((d) =>
    add(content, "path", { d, class: "track", "marker-end": "url(#arrow)" }),
  );
  const nodes = cfg.nodes.map(([name, sub, x, y, icon], i) => {
    const g = add(content, "g", {
      class: "node",
      tabindex: "0",
      role: "button",
      "aria-label": name,
      "data-index": i,
      transform: `translate(${x} ${y})`,
    });
    add(g, "ellipse", { class: "aura", cx: "0", cy: "24", rx: "86", ry: "45" });
    const platform = add(g, "g", { class: "platform" });
    add(platform, "path", {
      class: "front",
      d: "M-74 24 L0 62 L74 24 L74 43 L0 82 L-74 43 Z",
    });
    add(platform, "path", { class: "right", d: "M0 62 L74 24 L74 43 L0 82 Z" });
    add(platform, "path", { class: "top", d: "M-74 24 L0 -14 L74 24 L0 62 Z" });
    add(platform, "path", {
      class: "surface",
      d: "M-53 17 L0 -11 L53 17 L0 45 Z",
    });
    add(platform, "path", {
      class: "pedestal",
      d: "M-33 5 L0 -12 L33 5 L33 18 L0 35 L-33 18 Z",
    });
    add(platform, "path", {
      class: "pedestal-top",
      d: "M-33 5 L0 -12 L33 5 L0 22 Z",
    });
    illustrate(platform, icon);
    add(platform, "rect", {
      x: "-61",
      y: "61",
      width: "122",
      height: "38",
      rx: "7",
      fill: "#fff9ef",
      stroke: "#bda790",
    });
    add(platform, "text", { class: "name", x: "0", y: "77" }, name);
    add(platform, "text", { class: "sub", x: "0", y: "91" }, sub);
    return g;
  });
  const packet = add(content, "circle", {
    class: "packet",
    r: "7",
    visibility: "hidden",
  });
  const prev = document.getElementById("prev"),
    next = document.getElementById("next"),
    play = document.getElementById("play"),
    reset = document.getElementById("reset"),
    replay = document.getElementById("replay"),
    rail = document.getElementById("timeline"),
    reduce = matchMedia("(prefers-reduced-motion: reduce)");
  let index = 0,
    playing = false,
    timer,
    frame;
  const buttons = cfg.steps.map((s, i) => {
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = `${String(i + 1).padStart(2, "0")} ${s[0]}`;
    b.addEventListener("click", () => {
      stop();
      index = i;
      render(true);
    });
    rail.appendChild(b);
    return b;
  });
  function stop() {
    playing = false;
    svg.classList.remove("playing");
    clearTimeout(timer);
    cancelAnimationFrame(frame);
    packet.setAttribute("visibility", "hidden");
    play.textContent = "▶";
    play.setAttribute("aria-label", "Reproduzir");
  }
  function animate(paths, once = false) {
    cancelAnimationFrame(frame);
    packet.setAttribute("visibility", "hidden");
    if ((!playing && !once) || reduce.matches) return;
    let start = performance.now();
    packet.setAttribute("visibility", "visible");
    function tick(now) {
      if (!playing && !once) return;
      const progress = Math.max(0, Math.min(paths.length, (now - start) / 1100));
      const path = paths[Math.min(paths.length - 1, Math.floor(progress))];
      const t = progress >= paths.length ? 1 : progress % 1;
      const p = path.getPointAtLength(t * path.getTotalLength());
      packet.setAttribute("cx", p.x);
      packet.setAttribute("cy", p.y);
      if (progress < paths.length) frame = requestAnimationFrame(tick);
      else packet.setAttribute("visibility", "hidden");
    }
    frame = requestAnimationFrame(tick);
  }
  function render(once = false) {
    const s = cfg.steps[index];
    document.getElementById("counter").textContent =
      `ETAPA ${String(index + 1).padStart(2, "0")} / ${String(cfg.steps.length).padStart(2, "0")}`;
    document.getElementById("title").textContent = s[1];
    document.getElementById("description").textContent = s[2];
    document.getElementById("detail-text").textContent = s[3];
    const revealed = new Set(cfg.steps.slice(0, index + 1).flatMap((step) => step[4]));
    content.style.transform = index === 0 ? "translate(130px, 100px)" : index === 1 ? "translate(0px, 90px)" : "translate(0px, 0px)";
    const isAgent = document.body.dataset.diagram === "agent";
    const route = isAgent && index === 3 ? [3, 4] : isAgent && index === 5 ? [5, 6, 7] : [s[5]];
    const visited = new Set(cfg.steps.slice(0, index + 1).map((step) => step[5]));
    if (isAgent && index >= 3) visited.add(4);
    if (isAgent && index === 5) { visited.add(6); visited.add(7); }
    nodes.forEach((n, i) => {
      const visible = revealed.has(i);
      n.classList.toggle("future", !visible);
      n.classList.toggle("active", s[4].includes(i));
      n.setAttribute("aria-hidden", String(!visible));
      n.setAttribute("tabindex", visible ? "0" : "-1");
    });
    edges.forEach((e, i) => {
      e.classList.toggle("future", !visited.has(i));
      e.classList.toggle("active", route.includes(i));
    });
    buttons.forEach((b, i) =>
      i === index
        ? b.setAttribute("aria-current", "step")
        : b.removeAttribute("aria-current"),
    );
    prev.disabled = index === 0;
    next.disabled = index === cfg.steps.length - 1;
    animate(route.map((i) => edges[i]), once);
  }
  function advance() {
    if (!playing) return;
    if (index === cfg.steps.length - 1) {
      stop();
      render();
      return;
    }
    index++;
    render(true);
    timer = setTimeout(advance, 4500);
  }
  prev.onclick = () => {
    stop();
    index = Math.max(0, index - 1);
    render(true);
  };
  next.onclick = () => {
    stop();
    index = Math.min(cfg.steps.length - 1, index + 1);
    render(true);
  };
  reset.onclick = () => {
    stop();
    index = 0;
    render();
  };
  replay.onclick = () => {
    stop();
    render(true);
  };
  play.onclick = () => {
    if (playing) {
      stop();
      render();
      return;
    }
    if (index === cfg.steps.length - 1) index = 0;
    playing = true;
    if (!reduce.matches) svg.classList.add("playing");
    play.textContent = "Ⅱ";
    play.setAttribute("aria-label", "Pausar");
    render();
    timer = setTimeout(advance, 4500);
  };
  nodes.forEach((n, i) => {
    const select = () => {
      const found = cfg.steps.findIndex((s) => s[4].includes(i));
      if (found >= 0) {
        stop();
        index = found;
        render(true);
      }
    };
    n.addEventListener("click", select);
    n.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        select();
      }
    });
  });
  reduce.addEventListener("change", () => {
    if (reduce.matches) {
      stop();
      render();
    }
  });
  render();
})();
