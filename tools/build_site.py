#!/usr/bin/env python3
"""Generate the hetaw.de pages (home + subpages) from shared fragments."""
import pathlib, sys

ROOT = pathlib.Path(sys.argv[1])
PUZZLE = (ROOT / "assets" / "puzzle.svg").read_text(encoding="utf-8")
MAIL = "fahrnaz@hetaw.de"

def head(title, desc, path, extra=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://hetaw.de/{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://hetaw.de/assets/hetaw-wordmark.jpg?v=2">
<meta property="og:url" content="https://hetaw.de/{path}">
<meta name="theme-color" content="#0B1A33">
<link rel="icon" type="image/png" href="assets/favicon.png?v=2">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="assets/style.css?v=20261207a">{extra}
</head>
<body>
'''

NAV = [("how-it-works.html", "How it works"), ("for-practices.html", "For practices"),
       ("for-partners.html", "For partners"), ("about.html", "About"),
       ("book.html", "Book a call")]

def masthead(current):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>\n      ' for h, t in NAV)
    return f'''<header class="masthead">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="HETAW home">
      <img src="assets/hetaw-icon.png?v=2" alt="" width="36" height="36">
      <span>HETAW</span>
    </a>
    <nav class="nav" aria-label="Main">
      {links}<a class="cta" href="#contact">Get in touch</a>
    </nav>
  </div>
</header>

<main id="top">
'''

def contact(heading, intro=None, cards=True):
    cards_html = '''      <div class="cta-cards">
        <div class="cta-card"><p class="cta-who">GPs and gynaecologists</p><h3>Join the early-access list</h3><p>Tell us what a first-visit tool must look like to work in your practice. Practices on the list are invited to the pilot first.</p><a class="pill pill-gold" href="mailto:fahrnaz@hetaw.de?subject=HETAW%20early-access%20list%20%E2%80%94%20practice&body=Hello%20Fahrnaz%2C%0A%0AI%20would%20like%20to%20join%20the%20HETAW%20early-access%20list.%0A%0APractice%20/%20specialty%3A%0ACity%3A%0AWhat%20would%20make%20a%20first-visit%20tool%20workable%20for%20us%3A%0A%0ABest%20regards%2C%0A">Join the list</a></div>
        <div class="cta-card"><p class="cta-who">Endometriosis centres</p><h3>Validate HETAW on your data</h3><p>Retrospective validation on your cohort, clinical review of the question set, joint publication.</p><a class="pill pill-gold" href="mailto:fahrnaz@hetaw.de?subject=HETAW%20validation%20partnership%20%E2%80%94%20centre&body=Hello%20Fahrnaz%2C%0A%0AWe%20are%20interested%20in%20a%20validation%20partnership.%0A%0AInstitution%3A%0ARetrospective%20cohort%20%28approx.%20size%2C%20years%29%3A%0AContact%20for%20a%20first%20call%3A%0A%0ABest%20regards%2C%0A">Propose a validation partnership</a></div>
        <div class="cta-card"><p class="cta-who">Krankenkassen</p><h3>Start a validation cooperation</h3><p>A §68a SGB V cooperation leading to a selective-care pilot (§140a) with outcomes measurable against claims data.</p><a class="pill pill-gold" href="mailto:fahrnaz@hetaw.de?subject=HETAW%20validation%20cooperation%20%E2%80%94%20insurer&body=Hello%20Fahrnaz%2C%0A%0AWe%20would%20like%20to%20discuss%20a%20validation%20cooperation%20%28%C2%A768a%20SGB%20V%29.%0A%0AInsurer%20/%20department%3A%0AContact%20for%20a%20first%20call%3A%0A%0ABest%20regards%2C%0A">Request a first call</a></div>
      </div>
''' if cards else '''      <div class="cta-cards cta-cards-1">
        <div class="cta-card"><a class="pill pill-gold" href="{CTA_SINGLE}">{CTA_LABEL}</a></div>
      </div>
'''
    intro_html = f'      <p class="text">{intro}</p>\n' if intro else ""
    return f'''<section class="flow-contact" id="contact">
  <div class="wrap">
    <div class="contact-grid">
      <div>
        <p class="overline light">What you can do now</p>
        <h2>{heading}</h2>
{intro_html}        <p class="cta-next">Each button opens a short pre-addressed email. You will hear back within two working days with a proposal for a 20-minute call. Or write directly: <a class="mail" href="mailto:{MAIL}">{MAIL}</a>. You can also <a class="mail" href="book.html">pick a time for a 30-minute call</a>.</p>
      </div>
{cards_html}    </div>
  </div>
  <footer class="footer">
    <div class="wrap">
      <div class="foot-brand">
        <img src="assets/hetaw-icon.png" alt="" width="72" height="72">
        <div>
          <span class="brand-small"><b>HETAW<sup class="tm">™</sup></b><span>· Berlin</span></span>
          <p class="disclaimer">HETAW is a decision-support tool in development. It does not diagnose and is not yet available for clinical use. HETAW™ is an EU trade mark application (EUIPO No. 019447062).</p>
        </div>
      </div>
      <nav aria-label="Legal"><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a></nav>
    </div>
  </footer>
</section>

</main>
<script src="assets/motion.js?v=20261207a" defer></script>
</body>
</html>
'''

FIGURES = '''      <div class="figures">
        <div class="figure"><span class="num">10<small> yrs</small></span><span class="label">Median diagnostic delay</span><span class="note">From first symptoms to confirmed diagnosis</span></div>
        <div class="figure"><span class="num">74<small> %</small></span><span class="label">Receive a wrong diagnosis first</span><span class="note">At least one misdiagnosis before endometriosis is named</span></div>
        <div class="figure"><span class="num">510<small> k</small></span><span class="label">Confirmed cases in Germany</span><span class="note">BARMER Arztreport 2026 — many more undiagnosed</span></div>
      </div>
'''

JOURNEY_FIG = '''      <div class="fig">
        <div class="fig-today">
          <div class="fig-head"><div><span class="fig-kicker">Today</span><span class="fig-title">The scatter signature: one patient, five specialists, no connection</span></div><span class="fig-badge">10.4 yrs<small>median delay</small></span></div>
          <ol class="scatter">
            <li><strong>GP</strong><span>abdominal pain</span></li>
            <li><strong>Gastroenterologist</strong><span>bowel complaints</span></li>
            <li><strong>Gynaecologist</strong><span>painful periods</span></li>
            <li><strong>Urologist</strong><span>bladder symptoms</span></li>
            <li><strong>Pain clinic</strong><span>chronic pain</span></li>
          </ol>
          <p class="scatter-loop">… and back to the GP. Each specialist sees one fragment, treats it symptomatically and sends her home.</p>
        </div>
        <div class="fig-hetaw">
          <div class="fig-head"><div><span class="fig-kicker gold">With HETAW</span><span class="fig-title">Recognised at the first visit: five steps in one consultation</span></div></div>
          <ol class="flow">
            <li><span class="flow-n">1</span><strong>Patient presents</strong><span>GP or gynaecologist. Pain, cycle, bowel or bladder complaint.</span><em>first visit</em></li>
            <li><span class="flow-n">2</span><strong>Doctor opens HETAW</strong><span>Structured symptom history: pain, cycle, GI, urinary, fatigue.</span><em>2–3 minutes</em></li>
            <li class="flow-key"><span class="flow-n">3</span><strong>HETAW scores</strong><span>Risk score with plain-language reasons and confidence.</span><em>interpretable model</em></li>
            <li><span class="flow-n">4</span><strong>Doctor decides</strong><span>Watch and re-evaluate, order ultrasound or blood work, or refer.</span><em>doctor stays in charge</em></li>
            <li><span class="flow-n">5</span><strong>Earlier diagnosis</strong><span>Certified endometriosis centre confirms and treats.</span><em>years, not a decade</em></li>
          </ol>
          <p class="fig-foot">All inputs are entered by the doctor in the consultation. HETAW uses no insurer, claims or electronic-record data and does not communicate with the patient.</p>
        </div>
      </div>
      <p class="journey-note">Median delay of 10.4 years from first symptoms to diagnosis: Hudelist et al., Human Reproduction 2012 (Germany and Austria). The HETAW path describes the intended use of a decision-support tool still in validation.</p>
'''

ILLUSTRATION = '''        <figure class="bodymap">
          <img src="assets/endometriosis-blausen.jpg" alt="Medical illustration of endometriosis: uterus, fallopian tubes and ovaries with endometriosis lesions on the ovaries, the outer uterine wall and surrounding tissue; a small body outline shows the location of the pelvis" width="1400" height="930" loading="lazy">
          <figcaption>Endometriosis: tissue similar to the uterine lining growing on the ovaries, tubes, peritoneum and neighbouring organs. Illustration: Blausen Medical Communications, <a href="https://commons.wikimedia.org/wiki/File:Blausen_0349_Endometriosis.png" rel="noopener">Blausen 0349 Endometriosis</a>, <a href="https://creativecommons.org/licenses/by/3.0/" rel="noopener">CC BY 3.0</a>, via Wikimedia Commons.</figcaption>
        </figure>
'''

# ---------------------------------------------------------------- index
index = head("HETAW — Recognise endometriosis earlier, at the first visit",
             "HETAW is a decision-support app that helps GPs and gynaecologists recognise endometriosis earlier: a short structured symptom history at the first visit, an interpretable risk score with reasons, and the doctor decides.",
             "") + masthead(None) + '''
<section class="lp-hero">
  <div class="wrap lp-hero-grid">
    <div class="lp-hero-copy reveal">
      <p class="lp-kicker">Decision support for GPs and gynaecologists</p>
      <h1>Endometriosis is found <span class="hl">ten years</span> too late.</h1>
      <p class="lp-lede">At the first visit, the doctor enters a short structured symptom history. HETAW returns an interpretable risk score with the reasons behind it. The doctor decides whether to investigate or refer.</p>
      <div class="lp-actions">
        <a class="pill pill-solid" href="mailto:fahrnaz@hetaw.de?subject=HETAW%20early-access%20list%20%E2%80%94%20practice&body=Hello%20Fahrnaz%2C%0A%0AI%20would%20like%20to%20join%20the%20HETAW%20early-access%20list.%0A%0APractice%20/%20specialty%3A%0ACity%3A%0AWhat%20would%20make%20a%20first-visit%20tool%20workable%20for%20us%3A%0A%0ABest%20regards%2C%0A">Join the pilot list</a>
        <a class="pill pill-ghost" href="how-it-works.html">How it works</a>
      </div>
      <p class="lp-textlink">Endometriosis centre or Krankenkasse? <a href="for-partners.html">Partner on validation →</a></p>
      <p class="lp-status">In validation · Not yet available for clinical use</p>
    </div>
    <figure class="lp-hero-visual reveal delay-2">
      <img src="assets/endometriosis-blausen.jpg" alt="Medical illustration of endometriosis: uterus, fallopian tubes and ovaries with endometriosis lesions; a small body outline shows the location of the pelvis" width="1400" height="930">
      <figcaption>Illustration: Blausen Medical Communications, <a href="https://commons.wikimedia.org/wiki/File:Blausen_0349_Endometriosis.png" rel="noopener">Blausen 0349 Endometriosis</a>, <a href="https://creativecommons.org/licenses/by/3.0/" rel="noopener">CC BY 3.0</a></figcaption>
    </figure>
  </div>
</section>

<section class="lp-section lp-tint" id="problem">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">The problem</p>
      <h2>One disease, many doors</h2>
      <p>Endometriosis lesions are spread through the body, so the symptoms are too. A woman sees one doctor per complaint, and nobody connects the fragments.</p>
    </div>
    <div class="cards cards-3">
      <article class="card reveal"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><h3>10 years</h3><p>Median delay from first symptoms to diagnosis in Germany and Austria — 7.7 of them after the first gynaecologist visit.</p></article>
      <article class="card reveal delay-1"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l9 16H3z"/><path d="M12 10v4M12 17h.01"/></svg></span><h3>74 %</h3><p>Receive at least one wrong diagnosis first — irritable bowel, cystitis, "stress" — before endometriosis is named.</p></article>
      <article class="card reveal delay-2"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M16 11a4 4 0 1 0-8 0 4 4 0 0 0 8 0z"/><path d="M4 21a8 8 0 0 1 16 0"/></svg></span><h3>510,000</h3><p>Women with a confirmed diagnosis in Germany in 2024 — more than double 2005, and still below the true number affected.</p></article>
    </div>
    <div class="pz-wrap pz-wrap-home">
      <div class="pz-copy reveal">
        <h3 class="pz-h3">Left unrecognised, it does not stay in the pelvis.</h3>
        <p class="lp-p">The coloured pieces are what commonly follows years without a diagnosis: chronic pain, fatigue, infertility, bowel and bladder problems, pregnancy complications, depression and anxiety, autoimmune associations. The white pieces are rare — listed because they are the reason delay is not harmless.</p>
        <p class="lp-source" style="text-align:left;margin:0">Hudelist et al. 2012; BARMER Arztreport 2026; Shigesi et al. 2019; Gambadauro et al. 2019; Barnard et al. 2024. Illustration: Blausen Medical Communications, CC BY 3.0, modified.</p>
      </div>
      <div class="pz-stage reveal delay-1">
      ''' + PUZZLE + '''
      <div class="jg-legend"><span><i class="k1"></i>common consequences</span><span><i class="k2"></i>rare, low absolute risk</span></div>
    </div>
  </div>
    </div>
  </div>
</section>

<section class="lp-section" id="how">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">How HETAW works</p>
      <h2>A structured history in. A score with reasons out.</h2>
      <p>At the first visit the doctor enters a short structured symptom history; HETAW returns an interpretable risk score with the reasons behind it; the doctor decides. It does not diagnose, does not talk to the patient and uses no insurer or record data.</p>
    </div>
    <ol class="what-steps what-steps-row reveal delay-1">
      <li><span>i.</span><div><strong>The doctor enters a short symptom history</strong><p>Pain pattern, cycle, digestive, urinary and fatigue symptoms, reproductive history, prior consultations — two to three minutes.</p></div></li>
      <li><span>ii.</span><div><strong>HETAW returns a risk score with its reasons</strong><p>A calibrated pre-test risk score and the symptom patterns that drove it, in plain language. Interpretable by design.</p></div></li>
      <li><span>iii.</span><div><strong>The doctor decides</strong><p>Watch and re-evaluate, order ultrasound or blood work, or refer to a certified centre. HETAW supports the decision; it never makes it.</p></div></li>
    </ol>
    <div class="lp-head reveal" style="margin-top:56px">
      <h2 class="h2-small">The journey today — and with HETAW</h2>
    </div>
    <div class="today reveal">
      <div class="today-head"><span class="today-tag">Today</span><span class="today-title">One patient, five specialists, no connection</span><span class="today-badge">10.4 yrs<small>median delay</small></span></div>
      <ol class="today-row">
        <li><strong>GP</strong><span>abdominal pain</span></li>
        <li><strong>Gastroenterologist</strong><span>bowel complaints</span></li>
        <li><strong>Gynaecologist</strong><span>painful periods</span></li>
        <li><strong>Urologist</strong><span>bladder symptoms</span></li>
        <li><strong>Pain clinic</strong><span>chronic pain</span></li>
      </ol>
      <p class="today-loop">… and back to the GP. Each specialist sees one fragment, treats it symptomatically and sends her home. Years pass between the first visit and the right referral.</p>
    </div>
    <div class="with-head reveal"><img class="with-icon" src="assets/hetaw-icon.png" alt="" width="72" height="72"><span class="today-tag gold">With HETAW</span><span class="today-title">Recognised at the first visit: five steps in one consultation</span></div>
    <ol class="tl">
      <li class="reveal"><span class="tl-n">1</span><div class="card tl-card"><h3>Patient presents</h3><p>GP or gynaecologist. Pain, cycle, bowel or bladder complaint — the first visit.</p></div></li>
      <li class="reveal delay-1"><span class="tl-n">2</span><div class="card tl-card"><h3>Doctor opens HETAW</h3><p>A structured symptom history: pain, cycle, digestive, urinary and fatigue symptoms, reproductive history, prior consultations. Two to three minutes.</p></div></li>
      <li class="reveal delay-2"><span class="tl-n gold">3</span><div class="card tl-card tl-key"><h3>HETAW scores</h3><p>A calibrated risk score with plain-language reasons: which answers raised it, which lowered it, and how confident the estimate is. Interpretable model.</p></div></li>
      <li class="reveal delay-3"><span class="tl-n">4</span><div class="card tl-card"><h3>Doctor decides</h3><p>Watch and re-evaluate, order ultrasound or blood work, or refer to a certified endometriosis centre. The doctor stays in charge.</p></div></li>
      <li class="reveal delay-4"><span class="tl-n">5</span><div class="card tl-card"><h3>Earlier diagnosis</h3><p>The certified centre confirms and treats — years, not a decade, after the first symptoms.</p></div></li>
    </ol>
    <div class="lp-center reveal"><a class="pill pill-outline" href="how-it-works.html">How it works in detail</a></div>
  </div>
</section>

<section class="lp-section lp-tint" id="who">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">Who it is for</p>
      <h2>Built for the first consultation</h2>
    </div>
    <div class="cards cards-4">
      <a class="card card-link reveal" href="for-practices.html"><h3>General practitioners</h3><p>Often the first contact for pain, fatigue and cycle complaints — the entry point where endometriosis is least likely to be considered.</p><span class="more">For practices →</span></a>
      <a class="card card-link reveal delay-1" href="for-practices.html"><h3>Gynaecology practices</h3><p>A consistent, documented first-visit assessment that fits the consultation and makes the case for work-up or referral explicit.</p><span class="more">For practices →</span></a>
      <a class="card card-link reveal delay-2" href="for-partners.html"><h3>Endometriosis centres</h3><p>Better-prepared referrals — and HETAW's validation partners: the score is validated first on retrospective centre data.</p><span class="more">For partners →</span></a>
      <a class="card card-link reveal delay-3" href="for-partners.html"><h3>Krankenkassen</h3><p>Earlier recognition shortens the years of unresolved visits, tests and misdirected treatment — measurable against claims data.</p><span class="more">For partners →</span></a>
    </div>
  </div>
  </div>
</section>

''' + contact("Three ways to work with HETAW now.")

# ---------------------------------------------------------------- how it works
how = head("How HETAW works — the problem, the method, the validation",
           "What endometriosis is, why it is found late, how HETAW's first-visit risk score works, and how it is validated before use.",
           "how-it-works.html") + masthead("how-it-works.html") + '''
<section class="lp-hero sub-hero">
  <div class="wrap">
    <div class="lp-hero-copy reveal">
      <p class="lp-kicker">How it works</p>
      <h1>Three minutes at the first visit. One interpretable score.</h1>
      <p class="lp-lede">HETAW is a decision-support app for GPs and gynaecologists. It does not diagnose and does not use insurer data: everything it scores is entered by the doctor in the consultation.</p>
      <div class="lp-actions"><a class="pill pill-solid" href="mailto:fahrnaz@hetaw.de?subject=HETAW%20early-access%20list%20%E2%80%94%20practice&body=Hello%20Fahrnaz%2C%0A%0AI%20would%20like%20to%20join%20the%20HETAW%20early-access%20list.%0A%0APractice%20/%20specialty%3A%0ACity%3A%0AWhat%20would%20make%20a%20first-visit%20tool%20workable%20for%20us%3A%0A%0ABest%20regards%2C%0A">Join the pilot list</a><a class="pill pill-ghost" href="#method">See the method</a></div>
      <p class="lp-status">In validation · Not yet available for clinical use</p>
    </div>
  </div>
</section>

<section class="lp-section" id="problem">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">The problem</p>
      <h2>Scattered complaints, one disease, nobody connecting them</h2>
      <p>Endometriosis is tissue similar to the uterine lining growing outside the uterus — on the ovaries, the bowel, the bladder, the peritoneum, sometimes the diaphragm or nerves. Because the lesions are spread through the body, so are the symptoms. A woman sees one doctor per complaint. The first consultation is where the pattern is most often missed — and where it could most easily be caught.</p>
    </div>
    <div class="cards cards-3">
      <article class="card reveal"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><h3>10 years</h3><p>Median delay from first symptoms to diagnosis in Germany and Austria — 7.7 of them after the first gynaecologist visit.</p></article>
      <article class="card reveal delay-1"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l9 16H3z"/><path d="M12 10v4M12 17h.01"/></svg></span><h3>74 %</h3><p>Receive at least one wrong diagnosis first — irritable bowel, cystitis, "stress" — before endometriosis is named.</p></article>
      <article class="card reveal delay-2"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M16 11a4 4 0 1 0-8 0 4 4 0 0 0 8 0z"/><path d="M4 21a8 8 0 0 1 16 0"/></svg></span><h3>510,000</h3><p>Women with a confirmed diagnosis in Germany in 2024 — more than double 2005, and still below the true number affected.</p></article>
    </div>
    <p class="lp-source reveal">Sources: Hudelist et al., Human Reproduction 2012; BARMER Arztreport 2026.</p>
  </div>
</section>

<section class="lp-section lp-tint" id="method">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">The method</p>
      <h2>A structured history in. A score with reasons out.</h2>
    </div>
    <ol class="what-steps what-steps-row reveal delay-1">
      <li><span>i.</span><div><strong>The doctor enters a short symptom history</strong><p>Pain pattern, cycle, digestive, urinary and fatigue symptoms, reproductive history, prior consultations — designed for two to three minutes and to capture the fragments that today go unconnected.</p></div></li>
      <li><span>ii.</span><div><strong>HETAW returns a risk score with its reasons</strong><p>A calibrated pre-test risk score and the symptom patterns that drove it, in plain language: which answers raised it, which lowered it, how confident the estimate is.</p></div></li>
      <li><span>iii.</span><div><strong>The doctor decides</strong><p>Watch and re-evaluate, order ultrasound or blood work, or refer to a certified endometriosis centre. HETAW supports the decision; it never makes it, and it does not diagnose.</p></div></li>
    </ol>
    <div class="lp-head reveal" style="margin-top:56px"><h2 class="h2-small">Three design principles</h2><p>What separates HETAW from a symptom checker.</p></div>
    <div class="cards cards-3">
      <article class="card reveal"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3a5 5 0 0 1 5 5v2a5 5 0 0 1-10 0V8a5 5 0 0 1 5-5z"/><path d="M4 21a8 8 0 0 1 16 0"/></svg></span><h3>The doctor stays in charge</h3><p>HETAW does not diagnose and does not communicate with the patient. It gives the doctor a structured, defensible basis for a decision he or she makes anyway.</p></article>
      <article class="card reveal delay-1"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 9h8M8 13h8M8 17h5"/></svg></span><h3>Everything scored is entered by the doctor</h3><p>No insurer, claims or electronic-record data. Consent stays inside the consultation, and the tool runs in any practice without an IT integration project.</p></article>
      <article class="card reveal delay-2"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l2.5 5 5.5.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9L9.5 8z"/></svg></span><h3>Explainable by design</h3><p>An interpretable model class, per-patient reasons, calibrated probabilities and a published model card — requirements of the MDR and the EU AI Act, treated as product features.</p></article>
    </div>
  </div>
</section>

<section class="lp-band" aria-label="Key facts">
  <div class="wrap stats">
    <div class="reveal"><strong data-count="10.4" data-suffix=" yrs">10.4 yrs</strong><span>median diagnostic delay</span></div>
    <div class="reveal delay-1"><strong data-count="74" data-suffix=" %">74 %</strong><span>misdiagnosed at least once</span></div>
    <div class="reveal delay-2"><strong data-count="3" data-suffix=" min">3 min</strong><span>structured history per patient</span></div>
    <div class="reveal delay-3"><strong data-count="0">0</strong><span>insurer or record data used</span></div>
  </div>
</section>

<section class="lp-section" id="research">
  <div class="wrap lp-split">
    <div class="reveal">
      <p class="lp-kicker">Research &amp; validation</p>
      <h2>Validated before it is used</h2>
      <p class="lp-p">HETAW is developed as research first. The question set is built from published evidence and clinical review, then evaluated on retrospective data from certified endometriosis centres before any practice uses it. Results are published openly.</p>
      <a class="pill pill-outline" href="for-partners.html">Validation partners</a>
    </div>
    <ol class="tl tl-compact">
      <li class="reveal"><span class="tl-n gold">Now</span><div class="card tl-card tl-key"><h3>First-visit symptom triage</h3><p>Question set development and retrospective validation with endometriosis centres.</p></div></li>
      <li class="reveal delay-1"><span class="tl-n">Next</span><div class="card tl-card"><h3>After the work-up</h3><p>Combining routine labs, ultrasound and MRI findings into a post-test likelihood.</p></div></li>
      <li class="reveal delay-2"><span class="tl-n">Later</span><div class="card tl-card"><h3>Care-pathway integration</h3><p>Pilot within a selective-care contract; CE marking as a medical device (Class IIa planned).</p></div></li>
    </ol>
  </div>
</section>

''' + contact("Help us validate it — three concrete ways.", "Centres with retrospective cohorts, clinicians who will review the question set, insurers who want measurable earlier recognition.")

# ---------------------------------------------------------------- for practices
practices = head("HETAW for GPs and gynaecology practices",
                 "What HETAW asks of a practice, what it gives back, and how to join the early-access list for the pilot.",
                 "for-practices.html") + masthead("for-practices.html") + '''
<section class="lp-hero sub-hero">
  <div class="wrap">
    <div class="lp-hero-copy reveal">
      <p class="lp-kicker">For practices</p>
      <h1>A structured reason to consider endometriosis — in the time of a normal consultation.</h1>
      <p class="lp-lede">GPs and office-based gynaecologists are not endometriosis specialists and have few minutes per patient. HETAW gives them a consistent question set and a score they can document and act on.</p>
      <div class="lp-actions"><a class="pill pill-solid" href="mailto:fahrnaz@hetaw.de?subject=HETAW%20early-access%20list%20%E2%80%94%20practice&body=Hello%20Fahrnaz%2C%0A%0AI%20would%20like%20to%20join%20the%20HETAW%20early-access%20list.%0A%0APractice%20/%20specialty%3A%0ACity%3A%0AWhat%20would%20make%20a%20first-visit%20tool%20workable%20for%20us%3A%0A%0ABest%20regards%2C%0A">Join the early-access list</a><a class="pill pill-ghost" href="how-it-works.html">How it works</a></div>
      <p class="lp-status">In validation · Not yet available for clinical use</p>
    </div>
  </div>
</section>

<section class="lp-section" id="who">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">Who it helps</p>
      <h2>The two doors most women walk through first</h2>
    </div>
    <div class="cards cards-2">
      <article class="card reveal"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3a5 5 0 0 1 5 5v2a5 5 0 0 1-10 0V8a5 5 0 0 1 5-5z"/><path d="M4 21a8 8 0 0 1 16 0"/></svg></span><h3>General practitioners</h3><p>Often the first contact for pain, fatigue and cycle complaints — and the entry point where endometriosis is least likely to be considered. HETAW gives the GP a structured reason to refer earlier.</p></article>
      <article class="card reveal delay-1"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 9h8M8 13h8M8 17h5"/></svg></span><h3>Gynaecology practices</h3><p>A consistent, documented first-visit assessment that fits the consultation and makes the case for work-up or referral explicit — including for patients with regular cycles.</p></article>
    </div>
  </div>
</section>

<section class="lp-section lp-tint" id="practice">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">In practice</p>
      <h2>What it asks of you, and what it gives back</h2>
    </div>
    <div class="cards cards-3">
      <article class="card reveal"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><h3>Two to three minutes</h3><p>A defined set of questions on pain pattern, cycle, digestive, urinary and fatigue symptoms, reproductive history and prior consultations, asked during the consultation.</p></article>
      <article class="card reveal delay-1"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0z"/><path d="M12 17v4"/></svg></span><h3>No integration project</h3><p>For the pilot HETAW runs as a standalone application; the doctor enters the history directly. Integration with practice-management systems through the standard German interfaces follows once the question set is validated.</p></article>
      <article class="card reveal delay-2"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 12l5 5L20 6"/></svg></span><h3>A documented decision</h3><p>A risk score with the reasons behind it, in plain language — a defensible basis for watching, investigating or referring, and a lower risk of both missing a case and over-referring.</p></article>
    </div>
    <div class="lp-chips reveal">
      <span>Doctor-entered data only</span><span>No patient app required</span><span>HETAW does not diagnose</span><span>Planned as a medical device (MDR Class IIa)</span>
    </div>
  </div>
</section>

<section class="lp-section" id="pilot">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">The pilot</p>
      <h2>What joining the early-access list means</h2>
    </div>
    <ol class="tl tl-compact">
      <li class="reveal"><span class="tl-n">1</span><div class="card tl-card"><h3>You write to us</h3><p>One email — which practice, which specialty, and what a first-visit tool must look like to work for you.</p></div></li>
      <li class="reveal delay-1"><span class="tl-n">2</span><div class="card tl-card"><h3>A 20-minute call</h3><p>We walk through the question set and how much time it realistically takes. Your feedback shapes the pilot design.</p></div></li>
      <li class="reveal delay-2"><span class="tl-n gold">3</span><div class="card tl-card tl-key"><h3>First invitation to the pilot</h3><p>Practices on the list are invited first once the question set is validated. No commitment, no cost in the pilot phase.</p></div></li>
    </ol>
  </div>
</section>

''' + contact("Join the early-access list.", "Tell us what would make a first-visit tool workable in your practice — how much time it can take, who completes the history, how it should be paid for. Practices on the list are the first to be invited to the pilot.", cards=False).replace("{CTA_SINGLE}","mailto:fahrnaz@hetaw.de?subject=HETAW%20early-access%20list%20%E2%80%94%20practice&body=Hello%20Fahrnaz%2C%0A%0AI%20would%20like%20to%20join%20the%20HETAW%20early-access%20list.%0A%0APractice%20/%20specialty%3A%0ACity%3A%0AWhat%20would%20make%20a%20first-visit%20tool%20workable%20for%20us%3A%0A%0ABest%20regards%2C%0A").replace("{CTA_LABEL}","Join the early-access list")

# ---------------------------------------------------------------- for partners
partners = head("HETAW for endometriosis centres, insurers and research partners",
                "How endometriosis centres, Krankenkassen and research partners can work with HETAW: retrospective validation, selective-care pilots, joint publication.",
                "for-partners.html") + masthead("for-partners.html") + '''
<section class="lp-hero sub-hero">
  <div class="wrap">
    <div class="lp-hero-copy reveal">
      <p class="lp-kicker">For partners</p>
      <h1>Validated with centres. Paid for by the system that saves the years.</h1>
      <p class="lp-lede">HETAW is validated first on retrospective data from certified endometriosis centres, and built for integration into selective-care contracts with statutory health insurers.</p>
      <div class="lp-actions"><a class="pill pill-solid" href="mailto:fahrnaz@hetaw.de?subject=HETAW%20validation%20partnership%20%E2%80%94%20centre&body=Hello%20Fahrnaz%2C%0A%0AWe%20are%20interested%20in%20a%20validation%20partnership.%0A%0AInstitution%3A%0ARetrospective%20cohort%20%28approx.%20size%2C%20years%29%3A%0AContact%20for%20a%20first%20call%3A%0A%0ABest%20regards%2C%0A">Propose a validation partnership</a><a class="pill pill-ghost" href="mailto:fahrnaz@hetaw.de?subject=HETAW%20validation%20cooperation%20%E2%80%94%20insurer&body=Hello%20Fahrnaz%2C%0A%0AWe%20would%20like%20to%20discuss%20a%20validation%20cooperation%20%28%C2%A768a%20SGB%20V%29.%0A%0AInsurer%20/%20department%3A%0AContact%20for%20a%20first%20call%3A%0A%0ABest%20regards%2C%0A">Request a first call (insurers)</a></div>
      <p class="lp-status">In validation · Not yet available for clinical use</p>
    </div>
  </div>
</section>

<section class="lp-section" id="who">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">Who we work with</p>
      <h2>Four kinds of partner, one validation plan</h2>
    </div>
    <div class="cards cards-4">
      <article class="card reveal"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/></svg></span><h3>Certified endometriosis centres</h3><p>Retrospective validation on your cohorts, clinical review of the question set, joint publication. In return: better-prepared referrals with a documented symptom history.</p></article>
      <article class="card reveal delay-1"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M17 6.5A6.5 6.5 0 0 0 6 12a6.5 6.5 0 0 0 11 5.5"/><path d="M4 10.5h9M4 13.5h9"/></svg></span><h3>Krankenkassen</h3><p>Every year of diagnostic delay is a year of paid but ineffective care. The route: a validation cooperation under §68a SGB V leading to a selective-care pilot under §140a SGB V, measurable against claims data.</p></article>
      <article class="card reveal delay-2"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l2.5 5 5.5.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9L9.5 8z"/></svg></span><h3>Research partners</h3><p>Epidemiologists, general-practice and gynaecology research groups: question set, validation design and results are developed as open research.</p></article>
      <article class="card reveal delay-3"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg></span><h3>Existing pathways</h3><p>Programmes such as ENDO-EVE standardise the initial assessment in gynaecology practices; HETAW adds the GP entry point and, later, integration of work-up results.</p></article>
    </div>
  </div>
</section>

<section class="lp-section lp-tint" id="research">
  <div class="wrap lp-split">
    <div class="reveal">
      <p class="lp-kicker">Research &amp; validation</p>
      <h2>Validated before it is used</h2>
      <p class="lp-p">The symptom question set is built from published evidence and clinical review, then evaluated on retrospective data from certified endometriosis centres before any practice uses it. Results are published openly, with a model card.</p>
      <a class="pill pill-outline" href="how-it-works.html#method">The method in detail</a>
    </div>
    <ol class="tl tl-compact">
      <li class="reveal"><span class="tl-n gold">Now</span><div class="card tl-card tl-key"><h3>First-visit symptom triage</h3><p>Question set development and retrospective validation with endometriosis centres.</p></div></li>
      <li class="reveal delay-1"><span class="tl-n">Next</span><div class="card tl-card"><h3>After the work-up</h3><p>Combining routine labs, ultrasound and MRI findings into a post-test likelihood.</p></div></li>
      <li class="reveal delay-2"><span class="tl-n">Later</span><div class="card tl-card"><h3>Care-pathway integration</h3><p>Pilot within a selective-care contract; CE marking as a medical device (Class IIa planned).</p></div></li>
    </ol>
  </div>
</section>

<section class="lp-section" id="offer">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">What a partnership looks like</p>
      <h2>Clear roles, no data leaving your institution</h2>
    </div>
    <div class="cards cards-3">
      <article class="card reveal"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/></svg></span><h3>Your data stays with you</h3><p>Retrospective analyses run under your governance — on site or on pseudonymised extracts under a data-use agreement. HETAW receives results, not records.</p></article>
      <article class="card reveal delay-1"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 12l5 5L20 6"/></svg></span><h3>Pre-registered protocol</h3><p>Endpoints, cohort definition and analysis plan are fixed and registered before the data is touched; the publication is joint.</p></article>
      <article class="card reveal delay-2"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><h3>Light on your time</h3><p>A first call, a feasibility check on the cohort, then a defined review of the question set by one or two clinicians — a handful of hours in total.</p></article>
    </div>
  </div>
</section>

''' + contact("Three ways to work with HETAW now.")

# ---------------------------------------------------------------- about
about = head("About HETAW", "HETAW is a pre-incorporation digital-health venture in Berlin, founded by data scientist Fahrnaz Jayrannejad.",
             "about.html") + masthead("about.html") + '''
<section class="lp-hero sub-hero">
  <div class="wrap">
    <div class="lp-hero-copy reveal">
      <p class="lp-kicker">About</p>
      <h1>Founded in Berlin by a data scientist who read the diagnostic-delay numbers and did not accept them.</h1>
      <p class="lp-lede">HETAW is a pre-incorporation digital-health venture in Berlin. It is built as research first, with clinicians, epidemiologists and endometriosis centres.</p>
      <div class="lp-actions"><a class="pill pill-solid" href="mailto:fahrnaz@hetaw.de?subject=HETAW%20%E2%80%94%20enquiry&body=Hello%20Fahrnaz%2C%0A%0A">Write to Fahrnaz</a><a class="pill pill-ghost" href="book.html">Book a call</a></div>
      
    </div>
  </div>
</section>

<section class="lp-section" id="founder">
  <div class="wrap lp-split">
    <div class="reveal">
      <p class="lp-kicker">Founder</p>
      <h2>Fahrnaz Jayrannejad</h2>
      <p class="lp-p">Berlin-based data scientist with an MSc in AI and a background in software engineering, proteomics and bioinformatics, after eight years building machine-learning systems in industry. She works on HETAW full time.</p>
      <p class="lp-p">The company works with clinicians, epidemiologists and endometriosis centres in Berlin and across Germany, and is building its scientific advisory board.</p>
    </div>
    <figure class="founder-photo reveal delay-1"><img src="assets/fahrnaz-portrait.jpg" alt="Fahrnaz Jayrannejad" width="180" height="240"></figure>
  </div>
</section>

<section class="lp-section lp-tint" id="name">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">The name</p>
      <h2>Health · Earlier · Through · Awareness</h2>
      <p>HETAW™ stands for what the product is meant to do: bring health earlier, by making a pattern visible that today goes unseen. The eclipse in the logo is the disease hidden behind everyday complaints; the line that follows is the moment it is recognised.</p>
    </div>
    <div class="lp-brandband reveal" aria-label="HETAW — Health · Earlier · Through · Awareness"><img src="assets/hetaw-wordmark.jpg?v=2" alt="HETAW — Health · Earlier · Through · Awareness" width="1600" height="800"></div>
  </div>
</section>

<section class="lp-section" id="status">
  <div class="wrap">
    <div class="lp-head reveal">
      <p class="lp-kicker">Where we are</p>
      <h2>Research stage, Berlin, November 2026</h2>
    </div>
    <div class="cards cards-3">
      <article class="card reveal"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/></svg></span><h3>Question set in development</h3><p>Built from published evidence; clinical review and retrospective validation with endometriosis centres are the next steps.</p></article>
      <article class="card reveal delay-1"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/></svg></span><h3>Regulatory path defined</h3><p>Planned as a medical device under the MDR (Class IIa) and as a high-risk AI system under the EU AI Act; interpretability and a model card are design requirements.</p></article>
      <article class="card reveal delay-2"><span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l2.5 5 5.5.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9L9.5 8z"/></svg></span><h3>Name protected</h3><p>HETAW is filed as an EU trade mark (EUIPO No. 019447062). The company is in formation; the site is run by the founder personally until then.</p></article>
    </div>
  </div>
</section>

''' + contact("Get in touch.", cards=False).replace("{CTA_SINGLE}","mailto:fahrnaz@hetaw.de?subject=HETAW%20%E2%80%94%20enquiry&body=Hello%20Fahrnaz%2C%0A%0A").replace("{CTA_LABEL}","Write to Fahrnaz")

# ---------------------------------------------------------------- book a call
book = head("Book a call with HETAW", "Pick a time for a 30-minute video call with Fahrnaz Jayrannejad, founder of HETAW. Weekdays 10:00–12:00 and 17:00–19:00 Berlin time.",
            "book.html", '\n<link rel="stylesheet" href="assets/book.css?v=20261207a">') + masthead("book.html") + '''
<section class="lp-hero sub-hero">
  <div class="wrap">
    <div class="lp-hero-copy reveal">
      <p class="lp-kicker">Book a call</p>
      <h1>Pick a time for a 30-minute call.</h1>
      <p class="lp-lede">Choose a day and a time, add a few details, and send the request from your own email. Fahrnaz confirms with a calendar invitation and a video link.</p>
    </div>
    <div class="bk-card" id="book">
      <div class="bk-about">
        <div class="bk-who"><img src="assets/hetaw-icon.png?v=2" alt="" width="56" height="56"><div><b>Fahrnaz Jayrannejad</b><span>Founder, HETAW · Berlin</span></div></div>
        <ul class="bk-facts">
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg><span>30 minutes</span></li>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3"/></svg><span>Video call: Google Meet, Zoom or Teams, or phone</span></li>
          <li><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg><span>Mon to Fri, 10:00–12:00 and 17:00–19:00 Berlin time</span></li>
        </ul>
        <div>
          <p>For practices, endometriosis centres, insurers, research partners, investors and anyone who wants to work with HETAW.</p>
          <p>The time is not reserved until Fahrnaz confirms it by email.</p>
        </div>
      </div>
      <div class="bk-main" aria-live="polite">
        <noscript><p class="bk-noscript">The calendar needs JavaScript. You can also write to <a class="mail" href="mailto:fahrnaz@hetaw.de">fahrnaz@hetaw.de</a> and suggest a time.</p></noscript>
        <div id="pick" class="bk-pick">
          <div>
            <div class="bk-step"><h2>Choose a day</h2><small id="range"></small></div>
            <div class="bk-cal" id="cal" role="group" aria-label="Available days"></div>
            <p class="bk-tz" id="tz"></p>
          </div>
          <div class="bk-times">
            <div class="bk-step"><h2>Choose a time</h2></div>
            <h3 id="dayname"></h3>
            <div id="slots"></div>
          </div>
        </div>
        <div id="details" hidden>
          <div class="bk-step"><h2>Your details</h2></div>
          <div class="bk-chip"><div><b id="c-when"></b><br><span id="c-local"></span></div><button class="bk-link" type="button" id="change">Change time</button></div>
          <form id="form" class="bk-form" novalidate>
            <div class="bk-f"><label for="f-name">Name</label><input id="f-name" autocomplete="name" required></div>
            <div class="bk-f"><label for="f-email">Email</label><input id="f-email" type="email" autocomplete="email" required></div>
            <div class="bk-f bk-w"><label for="f-org">Organisation and role <i>(optional)</i></label><input id="f-org" autocomplete="organization"></div>
            <div class="bk-f"><label for="f-topic">What is the call about?</label>
              <select id="f-topic" required><option value="">Choose one</option><option>Practice: early-access list or pilot</option><option>Clinical or research collaboration</option><option>Health insurer cooperation</option><option>Investment or funding</option><option>Co-founder or joining the team</option><option>Accelerator, programme or partnership</option><option>Something else</option></select></div>
            <div class="bk-f"><label for="f-video">How should we meet?</label>
              <select id="f-video"><option>Google Meet</option><option>Zoom</option><option>Microsoft Teams</option><option>Phone</option></select></div>
            <div class="bk-f bk-w"><label for="f-note">Anything to prepare? <i>(optional)</i></label><textarea id="f-note"></textarea>
              <p class="bk-hint">Please do not include patient or health data. This form stores and sends nothing; it only prepares an email that you send yourself.</p></div>
            <p class="bk-hint bk-err" id="err" role="alert"></p>
            <div class="bk-row"><button class="bk-btn" type="submit">Prepare my request</button><button class="bk-btn bk-ghost" type="button" id="back">Back</button></div>
          </form>
        </div>
        <div id="done" class="bk-done" hidden>
          <h2>Your request is ready to send</h2>
          <div class="bk-chip"><div><b id="d-when"></b><br><span id="d-local"></span></div></div>
          <div class="bk-row"><a class="bk-btn" id="mail" href="mailto:fahrnaz@hetaw.de">Open in my email app</a><button class="bk-btn bk-ghost" type="button" id="copy">Copy message</button><button class="bk-link" type="button" id="again" style="margin-left:0">Pick another time</button></div>
          <p>If your email app does not open, copy the message below and send it to <span class="bk-addr" id="addr"></span>.</p>
          <div class="bk-msg" id="msg"></div>
          <p class="bk-note">The time is not reserved until Fahrnaz confirms. You will get a calendar invitation with the video link by email.</p>
        </div>
      </div>
    </div>
  </div>
</section>

''' + contact("Prefer to write first?", cards=False).replace("{CTA_SINGLE}","mailto:fahrnaz@hetaw.de?subject=HETAW%20%E2%80%94%20enquiry&body=Hello%20Fahrnaz%2C%0A%0A").replace("{CTA_LABEL}","Write to Fahrnaz").replace('<script src="assets/motion.js', '<script src="assets/book.js?v=20261207a" defer></script>\n<script src="assets/motion.js')

for name, html in [("index.html", index), ("how-it-works.html", how), ("for-practices.html", practices),
                   ("for-partners.html", partners), ("about.html", about), ("book.html", book)]:
    (ROOT / name).write_text(html, encoding="utf-8")
    print("wrote", name, len(html))
