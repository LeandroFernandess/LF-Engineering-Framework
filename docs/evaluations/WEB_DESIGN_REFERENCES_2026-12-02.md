# Web design references — selective evaluation

Date: 2026-12-02. Scope: public text and linked category pages, not a visual or
interactive audit of every example. Catalog claims, names and availability may
change. No templates, screenshots, assets, code, accounts or integrations were
imported. The recommendations below are LF interpretations, not claims of
validated user outcomes by the galleries.

| Reference and inspected scope | Directly observed in the source | Selective application in LF |
| --- | --- | --- |
| [Scrolltide](https://www.scrolltide.co/) and its [components](https://www.scrolltide.co/components) | Presents scroll-driven templates, interactive components and shaders; e.g. its description of Zenith describes a morphing navigation. Some items are premium. | Consider the purpose, entry/exit, fallback and mobile/desktop cost of rich motion. A catalog does not justify adding motion or a dependency. |
| [Navbar Gallery](https://www.navbar.gallery/) and its [mobile](https://www.navbar.gallery/mobile-navigation) and [mega-menu](https://www.navbar.gallery/type/mega-menu) categories | Catalogs navigation by type, device and visual style. | Compare patterns against actual information architecture and test expanded states, focus, keyboard and touch. |
| [Footer Design](https://www.footer.design/) and its [grid category](https://www.footer.design/styles/grid) | Organizes footer examples by visual categories including typography, grid, cards and animation. | Evaluate content grouping, responsive order, readability and actual destinations, rather than adopting a decorative style alone. |
| [CTA Gallery](https://www.cta.gallery/) and [form category](https://www.cta.gallery/categories/form) | Catalogs buttons, forms, modal, navigation, pricing and other CTA types; screenshots belong to their respective owners. | Match action label, destination and states to the user's journey; a gallery selection does not demonstrate conversion. |
| [Refero Styles](https://styles.refero.design/) and [one Vercel-labeled entry](https://styles.refero.design/style/f24daf3a-d43f-4dec-85a9-8ac1d5148a03) | Offers design descriptions and an AI-readable `DESIGN.md`; the inspected entry lists colors and typography tokens. | Treat generated descriptions as candidate data, verify against the real source and approved project tokens, and distinguish observed from inferred values. |

## Supporting primary guidance

[W3C disclosure navigation example](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/) illustrates button/link semantics, keyboard operation and notes that typical site navigation does not require a menu widget role. It is an example requiring real browser and assistive-technology testing. [W3C page regions](https://www.w3.org/WAI/tutorials/page-structure/regions/) describes structural landmarks including navigation and footer. [W3C animation from interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) discusses disabling non-essential interaction-triggered movement and identifies the criterion as Level AAA; LF's existing reduced-motion contract remains applicable without claiming conformance from this reference alone.

## Adopted scope

The canonical design/performance module now includes contextual prompts for
these five surfaces, and `lf-design` routes to them. Existing approved palettes,
artifact contracts, performance checks and conditional motion review remain
authoritative. The reference catalogs are optional and are not evidence of user
research, accessibility, conversion lift or suitability for a particular product.
