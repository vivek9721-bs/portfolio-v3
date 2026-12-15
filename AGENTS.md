# Portfolio v3 (lab notebook)

Personal site of Vivekvardhan Panchala, designed as an instrumentation student's lab notebook: every AI system is drawn as a signal chain, every claim is a measured result. The diagrams draw themselves as you scroll (GSAP ScrollTrigger, loaded from a CDN).

## Files
| File | Role |
|---|---|
| `build.py` | **Source of the page.** Holds the copy, the diagram data and the SVG generator. Writes `index.html`. |
| `page.css` | Page styles. `build.py` inlines it into `index.html`. Starts with the Hallmark design stamp (decisions and waivers). |
| `tokens.css` | Colours (OKLCH), fonts, spacing scale. Change colours or fonts here. |
| `base.css` | Base rules (reset, focus ring, reduced motion). |
| `index.html` | Generated. Do not edit by hand; edit `build.py` or `page.css`, then run `python build.py`. |
| `resume.pdf` | Served by the Résumé links. |

## Edit
1. Text, projects, numbers, diagram boxes and handwritten notes: edit `build.py` (`HERO`, `RAG`, `CREDIT`, `DOCS` diagrams and the HTML template).
2. Run `python build.py` (any Python 3, no packages needed).
3. Double-click `index.html` to preview (needs internet for fonts and GSAP).

## Deploy
vercel.com > import this repo > Framework preset **Other**. Or GitHub Pages on `main`.

## AI assistants
- Edit `build.py` / `page.css` / `tokens.css`, never `index.html` directly; then run `python build.py`.
- Every colour and font goes through a token in `tokens.css`; spacing uses the `--space-*` tokens.
- Never invent metrics; every number is a real result from the owner's projects.
- No eyebrow labels, no tracked capitals, no em dashes, no orange or red accents.
- The diagrams must stay visible without JavaScript and with reduced motion (GSAP only animates them in).
- `.unslop-anything/visits/` holds the last design review (21/24).
