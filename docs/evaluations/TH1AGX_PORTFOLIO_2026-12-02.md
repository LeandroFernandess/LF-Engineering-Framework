# Interactive portfolio — technical evaluation

Date: 2026-12-02. Source: [th1agx/portifolio](https://github.com/th1agx/portifolio), commit `2430847d8d383d2cdb4b78489f5c0752fc76a7b3`. Reviewed README, manifest and selected implementation files; did not run the site, install its dependencies, profile it, verify deployment or audit the entire repository. Code observations are not proof of usability, performance or accessibility in production.

## Observations and transferable lessons

| Evidence at inspected commit | Observed mechanism | LF interpretation and limitation |
| --- | --- | --- |
| [Scene queue](https://github.com/th1agx/portifolio/blob/2430847d8d383d2cdb4b78489f5c0752fc76a7b3/src/site/fila.ts) | Queues work around interaction and idle time, has readiness timeouts and proximity-based early start. | Scheduling may reduce contention but the proximity path can start work while another task runs; define concurrency and fast-scroll behavior rather than assume strict serialization. |
| [Preparation](https://github.com/th1agx/portifolio/blob/2430847d8d383d2cdb4b78489f5c0752fc76a7b3/src/cena/Precompilar.tsx) | Calls async shader compilation, initializes textures with yields, warms a frame and restores visibility. | Profile actual shader variants and first-visible frames; asynchronous preparation still has GPU, memory and synchronous costs. The source comments' performance claims were not reproduced. |
| [Context handling](https://github.com/th1agx/portifolio/blob/2430847d8d383d2cdb4b78489f5c0752fc76a7b3/src/cena/contexto.tsx) | Registers WebGL lost/restored listeners and remounts the scene on restoration. | Include usable fallback and explicitly test loss, repeated recovery and cleanup; listeners alone do not prove successful recovery. |
| [Opening](https://github.com/th1agx/portifolio/blob/2430847d8d383d2cdb4b78489f5c0752fc76a7b3/src/site/Abertura.tsx) and [clock](https://github.com/th1agx/portifolio/blob/2430847d8d383d2cdb4b78489f5c0752fc76a7b3/src/site/tempoGlobal.ts) | Feature-detects transferable canvas and worker, handles failure via alternate path and uses a shared time basis. | Define worker ownership, failure and teardown; test continuity and fallback rather than assume worker use guarantees smoothness. |
| [Scene handoff](https://github.com/th1agx/portifolio/blob/2430847d8d383d2cdb4b78489f5c0752fc76a7b3/src/cena/trilhaTela.ts) | Shares projected positions and dimensions between scenes. | Make coordinate space, state ownership, resize and reverse navigation explicit. |
| [Project dialog](https://github.com/th1agx/portifolio/blob/2430847d8d383d2cdb4b78489f5c0752fc76a7b3/src/site/Projetos.tsx) and [scroll behavior](https://github.com/th1agx/portifolio/blob/2430847d8d383d2cdb4b78489f5c0752fc76a7b3/src/site/Rolagem.tsx) | Source includes focus placement/return, Escape handling and a reduced-motion branch. | Useful evidence of intent, not a complete accessibility audit; test focus containment, motion alternatives and real devices. |

The README describes a rich 3D narrative, graphics, procedural audio and data
from project content. The manifest lists Next.js, React, Three.js, React Three
Fiber, GSAP and Lenis. These are project choices, not LF requirements. The
manifest references `scripts/capturar.mjs` and a Playwright test command; their
presence or successful execution was not established in this review.

No root LICENSE file was present in the inspected checkout. Do not assume
permission to copy its implementation, assets or identity. The Framework
adopts independently expressed engineering considerations only.

## Supporting references and adoption

[MDN OffscreenCanvas](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas) describes canvas use in workers; [MDN WebGL context loss](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event) describes the relevant event; [web.dev long tasks](https://web.dev/articles/optimize-long-tasks) discusses breaking up main-thread work. API support and actual benefit remain project- and device-dependent.

Existing LF motion and performance guidance already covers reduced motion,
cleanup, measured performance and model consistency. The conditional scene
guidance extends it with scheduling, initialization, failure recovery and scene
handoff concerns. No library, frame rate, target hardware or additional phase is
mandated.
