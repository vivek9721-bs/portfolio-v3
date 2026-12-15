"""Generates index.html from this script + page.css. Run: python build.py. Diagrams are static SVG (visible without JS); GSAP draws them."""
from html import escape as E
from pathlib import Path

HERE = Path(__file__).resolve().parent

W, CY, BW, BH = 1100, 150, 170, 76


def block(x, y, w, h, label, sub):
    return (f'<g class="stage"><rect class="ln box" x="{x}" y="{y}" width="{w}" height="{h}" rx="4" pathLength="1"/>'
            f'<text class="tx lab" x="{x + w / 2}" y="{y + h / 2 - 4}">{E(label)}</text>'
            f'<text class="tx sub" x="{x + w / 2}" y="{y + h / 2 + 18}">{E(sub)}</text></g>')


def wire(d, ax, ay):
    return (f'<g class="wire"><circle class="tx dot" cx="{d.split()[1]}" cy="{d.split()[2]}" r="3"/>'
            f'<path class="ln w" d="{d}" pathLength="1"/>'
            f'<path class="tx ah" d="M{ax - 9} {ay - 5} L{ax} {ay} L{ax - 9} {ay + 5} Z"/></g>')


def note(cx, top, bottom, text, pos):
    if pos == "above":
        ty, a0, a1 = top - 44, top - 36, top - 6
    else:
        ty, a0, a1 = bottom + 56, bottom + 32, bottom + 6
    arrow = f'M{cx - 34} {a0} Q{cx - 46} {(a0 + a1) / 2} {cx - 8} {a1}'
    tip = (f'M{cx - 16} {a1 + (-4 if pos == "above" else 4)} L{cx - 8} {a1} L{cx - 14} {a1 + (6 if pos == "above" else -6)}')
    return (f'<g class="note"><path class="ln n" d="{arrow}" pathLength="1"/><path class="ln n" d="{tip}" pathLength="1"/>'
            f'<text class="tx hand" x="{cx - 30}" y="{ty}">{E(text)}</text></g>')


def diagram(nodes, label):
    n = len(nodes)
    gap = (W - 40 - n * BW) / (n - 1)
    xs = [20 + i * (BW + gap) for i in range(n)]
    out, notes = [], []
    for i, nd in enumerate(nodes):
        x = xs[i]
        if "alt" in nd:
            a, b = nd["alt"]
            h2, ya, yb = 62, CY - 86, CY + 24
            out.append(block(x, ya, BW, h2, a["label"], a["sub"]))
            out.append(block(x, yb, BW, h2, b["label"], b["sub"]))
            if a.get("note"): notes.append(note(x + BW / 2, ya, ya + h2, a["note"], "above"))
            if b.get("note"): notes.append(note(x + BW / 2, yb, yb + h2, b["note"], "below"))
        else:
            out.append(block(x, CY - BH / 2, BW, BH, nd["label"], nd["sub"]))
            if nd.get("note"): notes.append(note(x + BW / 2, CY - BH / 2, CY + BH / 2, nd["note"], nd["pos"]))
        out.extend(notes); notes = []
        if i < n - 1:
            x0, x1 = x + BW, xs[i + 1]
            nxt = nodes[i + 1]
            if "alt" in nxt:
                mid = (x0 + x1) / 2
                for yy in (CY - 86 + 31, CY + 24 + 31):
                    out.append(wire(f"M {x0} {CY} H {mid} V {yy} H {x1}", x1, yy))
            elif "alt" in nd:
                mid = (x0 + x1) / 2
                for yy in (CY - 86 + 31, CY + 24 + 31):
                    out.append(wire(f"M {x0} {yy} H {mid} V {CY} H {x1}", x1, CY))
            else:
                out.append(wire(f"M {x0} {CY} H {x1}", x1, CY))
    split = any("alt" in nd for nd in nodes)
    vb = f"0 0 {W} 300" if split else f"0 34 {W} 236"
    return (f'<div class="scroller" tabindex="0" role="region" aria-label="Diagram, scrolls sideways on small screens"><svg class="diagram" viewBox="{vb}" role="img" aria-label="Diagram: {E(label)}">'
            + "".join(out) + "</svg></div>")


HERO = diagram([
    dict(label="Input", sub="PDF, photo, call"),
    dict(label="Model reads", sub="LLM or VLM", note="writes, never decides", pos="above"),
    dict(label="Code checks", sub="rules, validators", note="every digit, every quote", pos="below"),
    dict(label="Decision", sub="accept or review"),
], "how every system here is wired: input, model reads, code checks, decision")

RAG = diagram([
    dict(label="Call PDFs", sub="10 calls, 939 turns"),
    dict(label="Hybrid retrieval", sub="BM25 + BGE, RRF", note="MRR 0.707", pos="above"),
    dict(label="Gemini extract", sub="schema, temp 0"),
    dict(label="Quote check", sub="fuzzy match", note="0 of 54 failed", pos="below"),
    dict(label="Verdict", sub="later calls only"),
], "guidance tracker pipeline from call transcripts to verified verdicts")

CREDIT = diagram([
    dict(label="Applications", sub="307K, Home Credit"),
    dict(label="WoE binning", sub="16 features", note="monotonic bins", pos="above"),
    dict(label="Scorecard", sub="logistic to points"),
    dict(label="Reason codes", sub="points lost", note="0.024 Gini behind LightGBM", pos="below"),
    dict(label="Letter", sub="Gemini, guarded"),
], "credit explainer pipeline from application to reason letter")

DOCS = diagram([
    dict(label="Upload", sub="PDF or photo"),
    dict(label="Quality gate", sub="blur, skew, crop"),
    dict(alt=[dict(label="Qwen3-VL", sub="GPU, fine-tuned", note="97.0% fields"),
              dict(label="RapidOCR", sub="CPU, rules", note="90.9% PAN")]),
    dict(label="Validators", sub="Verhoeff, regex"),
    dict(label="Decision", sub="accept or review"),
], "document reader pipeline with a GPU vision model and a CPU OCR reader in parallel")


def results(rows):
    return '<dl class="results">' + "".join(
        f'<div><dt>{E(k)}</dt><dd class="figure">{v}</dd></div>' for v, k in rows) + "</dl>"


CSS = (HERE / "page.css").read_text(encoding="utf-8")

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vivekvardhan Panchala, AI engineer: a lab notebook</title>
<meta name="description" content="AI engineer from BITS Pilani who measures RAG, document readers and credit models before trusting them.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rethink+Sans:wght@400;800&family=IBM+Plex+Mono:wght@400&family=Caveat:wght@600&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to the experiments</a>
<header class="container head">
  <a class="wordmark" href="#top" aria-label="Vivekvardhan Panchala, home">Vivekvardhan Panchala</a>
  <nav aria-label="Sections"><a href="#experiments">Experiments</a><a href="#log">FinVij log</a><a href="#contact">Contact</a><a href="resume.pdf">Résumé</a></nav>
</header>

<main id="main">
<section class="container hero" id="top">
  <div class="hero-text">
    <h1>I measure AI before I trust&nbsp;it.</h1>
    <p class="lede">AI engineer building RAG, document readers and credit models that show evidence.</p>
    <div class="actions"><a class="btn" href="mailto:panchalavivek39@gmail.com">Email me</a><a class="btn ghost" href="resume.pdf">Download résumé</a></div>
  </div>
  <figure class="fig">{HERO}<p class="swipe">Swipe the diagrams sideways.</p><figcaption>Fig. 0. How every system below is wired. Electronics and Instrumentation at BITS Pilani, class of 2027.</figcaption></figure>
</section>

<section class="container exp" id="experiments">
  <div class="exp-head"><h2>Did management deliver?</h2>
  <p><strong>Hypothesis.</strong> A retrieval system can check every numeric promise in three years of Bajaj Finance earnings calls without inventing one quote.</p></div>
  <figure class="fig">{RAG}<figcaption>Fig. 1. Guidance tracker, drawn as you scroll.</figcaption></figure>
  {results([("0.707", "hybrid retrieval MRR"), ("0 of 54", "quotes that failed verification"), ("11 of 12", "checkable promises kept")])}
  <a class="more" href="https://github.com/vivek9721-bs/nbfc-guidance-tracker">Read the guidance tracker code</a>
</section>

<section class="exp well"><div class="container">
  <div class="exp-head"><h2>Why was this loan rejected?</h2>
  <p><strong>Hypothesis.</strong> A points scorecard can nearly match LightGBM and still tell every rejected applicant their real reasons.</p></div>
  <figure class="fig">{CREDIT}<figcaption>Fig. 2. Credit decision explainer.</figcaption></figure>
  {results([("0.024", "Gini given up against LightGBM"), ("20 of 20", "letters passing the compliance check"), ("62%", "of defaults in the riskiest 30%")])}
  <a class="more" href="https://github.com/vivek9721-bs/credit-decision-explainer">Read the credit explainer code</a>
</div></section>

<section class="container exp ruled">
  <div class="exp-head"><h2>Reading Indian KYC documents</h2>
  <p><strong>Hypothesis.</strong> A cheap CPU reader with strict validators can beat a fine-tuned vision model on PAN and Aadhaar.</p></div>
  <figure class="fig">{DOCS}<figcaption>Fig. 3. Document reader built at FinVij. The code is private.</figcaption></figure>
  {results([("97.0%", "vision model fields on 200 unseen documents"), ("90.9%", "PANs with every field right on CPU"), ("&lt;&nbsp;0.5&nbsp;s", "per native PDF")])}
</section>

<section class="container log" id="log">
  <h2>Six months at FinVij, logged</h2>
  <p class="cap">AI and ML intern, Practice School II, July to December 2026.</p>
  <table>
    <thead><tr><th scope="col">System</th><th scope="col">What I did</th><th scope="col">Measured</th></tr></thead>
    <tbody>
      <tr><th scope="row">Vision model</th><td>Retrained Qwen3-VL 4B</td><td class="figure">94.8% to 97.0%</td></tr>
      <tr><th scope="row">PAN and Aadhaar</th><td>Moved to RapidOCR on CPU</td><td class="figure">87.9% to 90.9%, 59.4% to 83.2%</td></tr>
      <tr><th scope="row">Business documents</th><td>CPU reader for GST, payslips, Udyam</td><td class="figure">100% latest GST set</td></tr>
      <tr><th scope="row">Default scorecard</th><td>18-month model, 4.4M bureau records</td><td class="figure">3 leaks caught</td></tr>
    </tbody>
  </table>
</section>

<section class="container contact" id="contact">
  <div class="contact-text">
    <h2>Bring me a model you don’t trust.</h2>
    <p class="lede">Open to AI and ML engineering roles, in fintech or anywhere accuracy matters.</p>
  </div>
  <dl class="reach">
    <div><dt>Email</dt><dd><a class="mail" href="mailto:panchalavivek39@gmail.com">panchalavivek39@gmail.com</a></dd></div>
    <div><dt>LinkedIn</dt><dd><a href="https://www.linkedin.com/in/vivekvardhan-panchala-b396532a6">vivekvardhan-panchala</a></dd></div>
    <div><dt>GitHub</dt><dd><a href="https://github.com/vivek9721-bs">vivek9721-bs</a></dd></div>
    <div><dt>Résumé</dt><dd><a href="resume.pdf">One page, PDF</a></dd></div>
  </dl>
</section>
</main>

<footer class="container foot"><p>Vivekvardhan Panchala, Hyderabad, 2026.</p><p>Diagrams drawn in SVG.</p></footer>

<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script>
<script>
(() => {{
  if (!window.gsap || !window.ScrollTrigger) return;
  gsap.registerPlugin(ScrollTrigger);
  const mm = gsap.matchMedia();
  mm.add("(prefers-reduced-motion: no-preference)", () => {{
    document.querySelectorAll("svg.diagram").forEach((svg) => {{
      const inHero = !!svg.closest(".hero");
      const lines = svg.querySelectorAll(".ln"), marks = svg.querySelectorAll(".tx");
      gsap.set(lines, {{ strokeDasharray: 1, strokeDashoffset: 1 }});
      gsap.set(marks, {{ opacity: 0 }}); gsap.set(svg.querySelectorAll(".box"), {{ fillOpacity: 0 }});
      const tl = gsap.timeline(inHero ? {{ delay: 0.15 }} : {{
        scrollTrigger: {{ trigger: svg, start: "top 85%", end: "bottom 50%", scrub: 0.6 }} }});
      svg.querySelectorAll(":scope > g").forEach((g) => {{
        const l = g.querySelectorAll(".ln"), m = g.querySelectorAll(".tx");
        if (l.length) tl.to(l, {{ strokeDashoffset: 0, duration: 0.5, ease: "none" }});
        const bx = g.querySelectorAll(".box"); if (bx.length) tl.to(bx, {{ fillOpacity: 1, duration: 0.25 }}, "-=0.2");
        if (m.length) tl.to(m, {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, "-=0.15");
      }});
      if (inHero) tl.duration(0.8);
    }});
  }});
}})();
</script>
</body>
</html>
'''
(HERE / "index.html").write_text(html, encoding="utf-8")
print("written", len(html))
