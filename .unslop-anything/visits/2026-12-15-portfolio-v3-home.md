Dr. Unslopovich's diagnosis
Verdict: A notebook that actually measured something; rare enough that I checked twice.
Stack: static HTML + CSS, GSAP 3.13 ScrollTrigger from CDN; web, desktop and phone.
Reviewed: home page (only page). Tasks: judge the work, contact or download résumé. Rendered at 375, 1280, 1440, 1920 (Hallmark render tier + Playwright).
Score: 21/24 Discharged  Task path 4 · Truth 4 · Native fit 3 · States 3 · Access ~3 · Specificity 4
Performance: Not profiled. Leads: 3 Google font families, 2 GSAP scripts (~70 KB), 4 gradient layers for the grid.

Noticeable
- index.html nav: under 60rem three of four anchors are hidden with no menu -> let the nav row scroll sideways instead of hiding links.
- index.html .scroller: on phones the diagrams scroll sideways with no cue and no keyboard focus -> caption "Swipe the diagram sideways" on phones, tabindex=0 with a label.

Minor
- page.css .diagram: at the phone min-width the mono sub-labels render near 10 px -> raise the phone min-width so they stay at 11 px or more.

Dismissed
- invented-stat (index.html results, 2 hits): every figure comes from the user's own measured work (validation pack, FinVij eval runs).

Worth keeping
- Signal-chain diagrams drawing with the scroll; hypothesis/result framing; ballpoint notes used only for measured facts.

Not checked
- Dark mode (none), 200% zoom, screen reader pass, real-device performance.
