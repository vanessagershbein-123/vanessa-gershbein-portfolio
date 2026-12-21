"""Builds Vanessa's multi-page site (v3: bolder look, playful copy). Shared header and contact block on every page."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / "site"
SITE = "https://vanessagershbein.com"


def public_url(filename):
    """The address Google should list for a page. Cloudflare serves pages without .html."""
    return SITE + "/" if filename == "index.html" else f"{SITE}/{filename.removesuffix('.html')}"

CRUMB_NAMES = {"preview-about.html": "About me", "about.html": "About me", "career.html": "My Career", "work.html": "Selected Work", "mba.html": "At McCombs", "made.html": "What I've Made", "photography.html": "Photography", "projects.html": "Projects &amp; Builds", "pterrys.html": "P. Terry's Founders Talk", "yellowbird.html": "Yellowbird Founder Talk", "kenvue.html": "Kenvue DFML Summit", "tomorrowx.html": "TomorrowX Summit", "trek.html": "Tech Trek", "camp.html": "Marketing Camp", "forte.html": "Forté Conference"}
DESCRIPTIONS = {
    "index.html": "Vanessa Gershbein: six years figuring out why people choose what they choose. MBA candidate at UT Austin McCombs, looking for a summer 2027 marketing role.",
    "about.html": "Step inside Vanessa Gershbein's head: West Coast raised, East Coast trained, now at UT Austin McCombs.",
    "career.html": "Vanessa Gershbein's career: six years in customer insights at TapResearch, Kantar, and Swayable, now an MBA candidate at McCombs.",
    "work.html": "Selected work by Vanessa Gershbein: brand strategy, creative testing, go-to-market, and media effectiveness, each with its result.",
    "mba.html": "Vanessa Gershbein at UT Austin McCombs: Hildebrand Scholar, Forté Fellow, MIINT Fellow, Marketing Fellow, and Board Fellow.",
    "made.html": "What Vanessa Gershbein makes outside work: film photography, side projects, things built with AI, and a learning hub for product marketing, product management and brand.",
    "photography.html": "Vanessa Gershbein's film photography, and the Brooklyn gallery show that raised $1,000+ for an after-school art program.",
    "projects.html": "Projects and builds by Vanessa Gershbein: this website, resin jewelry, and volunteering.",
    "kenvue.html": "What Vanessa Gershbein learned at Kenvue's Developing Future Marketing Leaders Summit about the tensions in brand management.",
    "pterrys.html": "What P. Terry's founders Kathy and Patrick Terry taught Vanessa Gershbein about building giving back into a business model.",
    "yellowbird.html": "Yellowbird co-founder George Milton's hot takes on brand, innovation, retail, and fundraising, recapped by Vanessa Gershbein.",
    "tomorrowx.html": "Vanessa Gershbein on the money and tensions behind the AI build-out, from TomorrowX Summit in Austin.",
    "trek.html": "What Vanessa Gershbein learned on the McCombs Tech Trek.",
    "camp.html": "What Vanessa Gershbein learned about insight at McCombs Marketing Camp.",
    "forte.html": "Vanessa Gershbein's recap of the Forté MBA Leadership Conference.",
}

def page(filename, title, current, body, home=False, back=("index.html", "Back home"), landing=False, preview=False):
    nav_about = ' aria-current="page"' if current == "about" else ""
    nav_home = ' aria-current="page"' if home or landing else ""
    here = CRUMB_NAMES.get(filename)
    crumb = "" if home or landing else f'<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a>' + ("" if back[0] == "index.html" else f'<span>/</span><a href="{back[0]}">{back[1].replace("Back to ", "")}</a>') + (f'<span>/</span><span aria-current="page">{here}</span>' if here else '') + '</nav>\n'
    explore_cur = ' is-current' if current in ("work", "career", "mba", "made") else ''
    desc = DESCRIPTIONS.get(filename, DESCRIPTIONS["index.html"])
    home_href = "preview-home.html" if preview else "index.html"
    resume_menu = '<div class="explore-menu resume-menu"><button type="button" class="explore-btn" aria-expanded="false" aria-controls="resume-list">Resume <svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button><ul class="explore-list" id="resume-list" hidden><li><a href="Vanessa-Gershbein-Resume-Brand-Marketing.pdf" download>Brand marketing resume</a></li><li><a href="Vanessa-Gershbein-Resume-Product-Marketing.pdf" download>Product marketing resume</a></li></ul></div>'
    chev = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    if True:  # recruiter-row header on every page
        cur = lambda k: ' aria-current="page"' if current == k else ''
        about_href = "preview-about.html" if preview else "about.html"
        more_cur = ' is-current' if current in ("mba", "made") else (' about-cur' if current == "about" else '')
        nav = (f'<nav aria-label="Main" class="nav-v2"><a class="d-only" href="{about_href}"{cur("about")}>About me</a><a href="work.html"{cur("work")}>Work</a><a href="career.html"{cur("career")}>Career</a>'
               f'<div class="explore-menu"><button type="button" class="explore-btn{more_cur}" aria-expanded="false" aria-controls="more-list">More {chev}</button><ul class="explore-list" id="more-list" hidden><li class="m-only"><a href="{about_href}">About me</a></li><li><a href="mba.html">At McCombs</a></li><li><a href="made.html">What I\'ve Made</a></li><li class="m-only"><a href="#contact">Say hello</a></li></ul></div>'
               f'{resume_menu}<a class="d-only" href="#contact">Say hello</a></nav>')
    else:
        nav = (f'<nav aria-label="Main"><a href="index.html"{nav_home}>Home</a><a href="about.html"{nav_about}>About me</a><div class="explore-menu"><button type="button" class="explore-btn{explore_cur}" aria-expanded="false" aria-controls="explore-list">Explore {chev}</button><ul class="explore-list" id="explore-list" hidden><li><a href="work.html">Selected Work</a></li><li><a href="career.html">My Career</a></li><li><a href="mba.html">At McCombs</a></li><li><a href="made.html">What I\'ve Made</a></li><li><a href="photography.html">Photography</a></li><li><a href="projects.html">Projects &amp; Builds</a></li></ul></div>'
               f'{resume_menu}<a href="#contact">Say hello</a></nav>')
    no_bubbles = filename not in ("career.html",)  # floating bubbles only on Career (About has the bubble mind; home has its bubble field)
    bubble = "" if no_bubbles else '<div class="page-bubbles" aria-hidden="true">' + ''.join(f'<button class="page-bubble b{i}" type="button" tabindex="-1"></button>' for i in range(1, 8)) + '</div>\n'
    bubble_js = "" if home else '<script src="bubble.js" defer></script>\n'  # still loaded for the back-home pop
    body = crumb + bubble + body
    foot_link = "" if home or landing else f'<a href="{back[0]}">← {back[1]}</a>'
    body_class = ' class="home site"' if home else (' class="inner site landing"' if landing else ' class="inner site"')
    # Tell Google which address is the real one (not the old Netlify copy); keep previews out of search.
    seo = ('<meta name="robots" content="noindex">' if preview
           else f'<link rel="canonical" href="{public_url(filename)}">\n<meta property="og:url" content="{public_url(filename)}">')
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{seo}
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://vanessagershbein.com/images/og-card.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="images/logo-vg.png">
<link rel="apple-touch-icon" href="images/logo-vg.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,800&family=Work+Sans:wght@400;600;700&family=Caveat:wght@600&family=Mrs+Saint+Delafield&display=swap">
<link rel="stylesheet" href="styles.css">
</head>
<body{body_class}>
<div>
<div class="wrap">
<header class="site-head">
  <a class="brand" href="{home_href}"><span class="avatar logo"><img src="images/logo-vg.png" alt="" width="96" height="96"></span>Vanessa Gershbein</a>
  {nav}
</header>
{body}
<section class="talk" id="contact">
  <p class="hand">psst, I love a good coffee chat</p>
  <div class="talk-info">
  <h2><span class="sig">Pick my brain</span> over coffee. Or a breakfast taco.</h2>
  <div class="rows">
    <div class="row"><span class="label">Email</span><a class="addr" id="email" href="mailto:vanessa.gershbein@my.utexas.edu">vanessa.gershbein@<wbr>my.utexas.edu</a><button class="copy" type="button" data-copy="email">Copy</button><span class="sr-only" aria-live="polite" data-copy-live></span></div>
    <div class="row"><span class="label">LinkedIn</span><a class="addr" href="https://www.linkedin.com/in/vanessa-gershbein/" target="_blank" rel="noopener">linkedin.com/in/vanessa-gershbein ↗</a></div>
    <div class="row"><span class="label">Based in</span><span>Austin, Texas</span></div>
  </div>
  </div>
</section>
<footer class="site-foot"><span>© 2026 Vanessa Gershbein</span>{foot_link}</footer>
</div>
</div>
<script>
document.querySelectorAll('.copy').forEach(function (btn) {{
  btn.addEventListener('click', function () {{
    var el = document.getElementById(btn.dataset.copy);
    var live = btn.parentNode.querySelector('[data-copy-live]');
    var done = function () {{ btn.textContent = 'Copied!'; if (live) live.textContent = 'Email address copied'; setTimeout(function () {{ btn.textContent = 'Copy'; if (live) live.textContent = ''; }}, 1500); }};
    var fallback = function () {{ var r = document.createRange(); r.selectNodeContents(el); var s = getSelection(); s.removeAllRanges(); s.addRange(r); }};
    if (navigator.clipboard && navigator.clipboard.writeText) {{ navigator.clipboard.writeText(el.textContent.trim()).then(done, fallback); }} else {{ fallback(); }}
  }});
}});
// Explore menu in the header
var menus = [];
document.querySelectorAll('.explore-menu').forEach(function (m) {{
  var btn = m.querySelector('.explore-btn'), list = m.querySelector('.explore-list');
  function set(open) {{ btn.setAttribute('aria-expanded', open); list.hidden = !open; m.classList.toggle('open', open); }}
  menus.push(set);
  btn.addEventListener('click', function (e) {{ e.stopPropagation(); var opening = list.hidden; menus.forEach(function (f) {{ f(false); }}); set(opening); }});
  document.addEventListener('click', function (e) {{ if (!m.contains(e.target)) set(false); }});
  document.addEventListener('keydown', function (e) {{ if (e.key === 'Escape' && !list.hidden) {{ set(false); btn.focus(); }} }});
  m.addEventListener('focusout', function (e) {{ if (e.relatedTarget && !m.contains(e.relatedTarget)) set(false); }});
}});
</script>
{bubble_js}</body>
</html>
"""
    (OUT / filename).write_text(html, encoding="utf-8")

# ---------- HOME ----------
page("index.html", "Vanessa Gershbein", "home", landing=True, body="""
<section class="lp-hero">
  <div class="lp-copy">
    <h1>Six years figuring out <span class="hl">why people choose what they choose.</span></h1>
    <p class="lp-lede">I'm Vanessa, an MBA candidate at UT Austin McCombs (Class of 2028). Before business school I worked in customer insights at TapResearch, Kantar, and Swayable. Now I'm looking for a marketing role for summer 2027.</p>
    <div class="lp-actions">
      <a class="lp-btn" href="about.html">Step inside my head <span aria-hidden="true">→</span></a>
    </div>
  </div>
  <div class="lp-field" data-facts="[&quot;My film photo show raised $1,000+ for an after-school art program.&quot;, &quot;One storyboard fix lifted brand awareness almost 10 points.&quot;, &quot;I spent two summers as a counselor in Yosemite.&quot;, &quot;1 of 5 fellows picked for McCombs&#x27; MIINT impact investing program.&quot;, &quot;I pour resin jewelry with pressed flowers.&quot;, &quot;I built this whole site with Claude.&quot;, &quot;Rollerskating is the one place I happily look a little silly.&quot;]">
    <button type="button" class="lp-float f1" aria-label="Pop a bubble for a fact about me"></button>
    <button type="button" class="lp-float f2" tabindex="-1" aria-hidden="true"></button>
    <button type="button" class="lp-float f3" tabindex="-1" aria-hidden="true"></button>
    <button type="button" class="lp-float f4" tabindex="-1" aria-hidden="true"></button>
    <button type="button" class="lp-float f5" tabindex="-1" aria-hidden="true"></button>
    <p class="lp-hint" aria-hidden="true">pop one, there's a fact inside</p>
    <p class="sr-only" aria-live="polite" data-fact-live></p>
  </div>
</section>

<section class="lp-logos" aria-label="Where I've worked and studied">
  <p>Where I've worked and studied</p>
  <div>
    <img src="images/logo-tapresearch.png" alt="TapResearch" width="400" height="295">
    <img src="images/logo-kantar.png" alt="Kantar" width="600" height="116">
    <img src="images/logo-swayable.png" alt="Swayable" width="79" height="81">
    <img src="images/logo-ut-seal-sm.png" alt="UT Austin" width="128" height="128">
    <img src="images/logo-northeastern-sm.png" alt="Northeastern University" width="128" height="128">
  </div>
</section>

<section class="lp-proof" aria-label="The short version">
  <p><span><b>6+</b> years in market research</span><span class="lp-tip-wrap"><b>100+</b> <button type="button" class="lp-tip" aria-describedby="brands-tip">brands advised</button><span class="lp-tip-box" id="brands-tip" role="tooltip">Across 60+ clients, from tech and CPG to retail, financial services, entertainment, and advocacy campaigns.</span></span><span><b>650+</b> studies</span><span class="lp-tip-wrap"><b>1 of 47</b> <button type="button" class="lp-tip" aria-describedby="gs-tip">Goldstar Achievers</button><span class="lp-tip-box" id="gs-tip" role="tooltip">Kantar's annual program for emerging talent. 47 people were chosen worldwide from 500+ applicants for leadership challenges, events with regional leadership, and one-on-one mentoring from a senior leader.</span></span></p>
</section>

<nav class="lp-index" aria-label="Explore">
  <a href="work.html"><span class="lp-i-title">Selected Work</span><span class="lp-i-desc">The projects I still bring up at dinner.</span><span class="lp-i-go" aria-hidden="true">→</span></a>
  <a href="career.html"><span class="lp-i-title">My Career</span><span class="lp-i-desc">Where I've been, newest first. The resume, with more personality.</span><span class="lp-i-go" aria-hidden="true">→</span></a>
  <a href="mba.html"><span class="lp-i-title">At McCombs</span><span class="lp-i-desc">What I'm learning and building as a first-year MBA.</span><span class="lp-i-go" aria-hidden="true">→</span></a>
  <a href="made.html"><span class="lp-i-title">What I've Made</span><span class="lp-i-desc">Film photography and side projects.</span><span class="lp-i-go" aria-hidden="true">→</span></a>
</nav>

<section class="lp-film" aria-labelledby="film-h">
  <div class="lp-film-head">
    <h2 id="film-h">Off the clock, I shoot film.</h2>
    <a href="photography.html">See all my photos <span aria-hidden="true">→</span></a>
  </div>
  <a class="lp-film-strip" href="photography.html" tabindex="-1" aria-hidden="true">
    <img src="images/strip-bubbles.jpg" alt="Kids chasing giant soap bubbles on a city street" loading="lazy" decoding="async">
    <img src="images/strip-mirror.jpg" alt="A woman seen from behind, her face reflected in a yellow hand mirror in afternoon light" loading="lazy" decoding="async">
    <img src="images/strip-laundry.jpg" alt="A red sheet drying on a line against a weathered white building, a child peeking from a window" loading="lazy" decoding="async">
    <img src="images/strip-sled.jpg" alt="A kid on a blue sled framed through a hole in the snow" loading="lazy" decoding="async">
    <img src="images/strip-runners.jpg" alt="Runners mid-stride on sunlit pavement, their long shadows stretching behind them" loading="lazy" decoding="async">
  </a>
</section>
<script src="landing.js" defer></script>
""")

# ---------- ABOUT ----------
page("about.html", "About Vanessa", "about", body="""
<section class="page-title">
  <h1>West Coast raised, East Coast trained, <span class="hl">now figuring out Texas.</span></h1>
</section>

<section class="about-quiet">
  <div class="route" aria-label="Places I've lived">
    <span>San Francisco</span><span>Boston</span><span>New York</span><span>Austin <em>now</em></span>
  </div>
</section>

<div class="home about-mind">
<section class="mind" aria-label="Step inside my head: what I believe about marketing">
  <p class="hero-line"><span class="invite">Step inside my head. Pop a thought.</span></p>
  <div class="mind-stage">
    <img class="me" src="images/face/face-5.jpg" alt="Vanessa Gershbein smiling, wearing a dark green blazer" width="404" height="404">
    <a class="thought belief-t t1" href="camp.html" style="--c:var(--sun)"><span class="puff p1" aria-hidden="true"></span><span class="puff p2" aria-hidden="true"></span><span class="t-title">A good brief is a good prompt.</span><span class="t-line">From Marketing Camp</span></a>
    <a class="thought belief-t t2" href="kenvue.html" style="--c:var(--cobalt)"><span class="puff p1" aria-hidden="true"></span><span class="puff p2" aria-hidden="true"></span><span class="t-title">Retailers don't care if your brand wins.</span><span class="t-line">From my Kenvue recap</span></a>
    <a class="thought belief-t t3" href="work.html#creative-h" style="--c:var(--tomato)"><span class="puff p1" aria-hidden="true"></span><span class="puff p2" aria-hidden="true"></span><span class="t-title">Everyday people can beat a celebrity.</span><span class="t-line">From my creative tests</span></a>
    <a class="thought belief-t t4" href="trek.html" style="--c:var(--pink)"><span class="puff p1" aria-hidden="true"></span><span class="puff p2" aria-hidden="true"></span><span class="t-title">Plan for how it fails.</span><span class="t-line">From the Tech Trek</span></a>
  </div>
</section>
</div>

<section class="about-section">
  <h2>The short version of my story</h2>
  <div class="prose">
    <p>I studied Communication Studies at Northeastern, with a minor in Environmental Studies and Sustainable Business Practices.</p>
    <p>Then I became the person brands called when they needed to understand their customers: first at TapResearch, then Kantar, then Swayable. The startups taught me to build from scratch and move fast. Kantar taught me rigor, and how to turn complex data into recommendations senior leaders could act on. Either way, I handed marketing leaders the insight, and they decided what to do with it.</p>
    <p>At some point I realized I wanted to be the one making the call. So now I'm at McCombs as a Hildebrand Scholar, Forté Fellow, MIINT Fellow, Marketing Fellow, and Board Fellow, getting ready to do exactly that.</p>
  </div>
</section>


<section class="about-section">
  <h2>A few things I love</h2>
  <ul class="loves">
    <li style="--c:var(--mint)"><strong>Backpacking</strong>Two summers as a counselor in Yosemite, and I've been chasing trails and road trips ever since.</li>
    <li style="--c:var(--pink)"><strong>Rollerskating</strong>The one place I happily look a little silly. Highly&nbsp;recommend!</li>
    <li style="--c:var(--paper)"><strong>Film photography</strong><span>See them on my <a href="photography.html">Photography</a>&nbsp;page.</span></li>
  </ul>
</section>
<script src="https://cdnjs.cloudflare.com/ajax/libs/matter-js/0.19.0/matter.min.js" defer></script>
<script src="mind.js" defer></script>
""")

# ---------- CAREER ----------
page("career.html", "Vanessa's Career", "career", body="""
<section class="page-title">
  <h1>Six years of <span class="hl">asking people why.</span></h1>
  <p>Newest first.</p>
  <div class="dl-menu down">
    <button type="button" class="dl-btn" aria-expanded="false" aria-controls="dl-list-top">Download resume <svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
    <div class="dl-list" id="dl-list-top" hidden>
      <p class="dl-ask">Which one?</p>
      <a href="Vanessa-Gershbein-Resume-Brand-Marketing.pdf" download>Brand marketing <span aria-hidden="true">↓</span></a>
      <a href="Vanessa-Gershbein-Resume-Product-Marketing.pdf" download>Product marketing <span aria-hidden="true">↓</span></a>
    </div>
  </div>
</section>
<div class="stack timeline">
  <article class="entry" style="--c:var(--tomato)">
    <div class="logo has-img"><img src="images/logo-ut-seal.png" alt="University of Texas at Austin seal"></div>
    <div>
      <span class="when">2026 – 2028</span>
      <h2>MBA</h2>
      <p class="where">UT Austin McCombs School of Business · Austin, TX</p>
      <ul>
        <li>Hildebrand Scholar (full-tuition merit scholarship) and Forté Fellow.</li>
        <li>Tech Club, Graduate Marketing Network, Graduate Women in Business, and Graduate Consulting Group.</li>
        <li><a href="https://www.turnermiint.org/" target="_blank" rel="noopener">MIINT Fellow</a>: selected as 1 of 5 fellows for a competitive, year-long global program focused on impact investment sourcing, due diligence, and investment recommendations.</li>
        <li><a href="https://www.mccombs.utexas.edu/centers-initiatives/center-for-customer-insight-and-marketing-solutions/marketing-fellows/" target="_blank" rel="noopener">Marketing Fellow</a>: chosen for McCombs' selective marketing leadership program, combining company-sponsored consulting projects with a focused marketing curriculum.</li>
        <li><a href="https://www.mccombs.utexas.edu/graduate/mba/full-time-mba/student-experience/fellows-groups-and-funds/golub-capital-board-fellows/" target="_blank" rel="noopener">Golub Capital Board Fellow</a>: a year as a non-voting board member of a local nonprofit, leading a strategic project on one of its key challenges.</li>
        <li>Currently hunting for a marketing role for summer 2027.</li>
      </ul>
    </div>
  </article>
  <article class="entry" style="--c:var(--cobalt)">
    <div class="logo has-img"><img src="images/logo-swayable.png" alt="Swayable logo"></div>
    <div>
      <span class="when">2024 – 2026</span>
      <h2>Manager → Senior Manager, Client Success &amp; Research</h2>
      <p class="where">Swayable · New York, NY</p>
      <ul>
        <li>Turned client feedback into AI-powered product capabilities, supporting 20+ late-stage sales opportunities worth $500K+ in pipeline.</li>
        <li>Led strategy validation for enterprise accounts, shaping messaging, go-to-market, and media investment decisions across $5.1M in annual recurring revenue.</li>
        <li>Advised 60+ brand and advocacy clients on marketing, product launches, innovation messaging, and public communications before they went to market.</li>
        <li>Synthesized 650+ creative effectiveness studies, each reading 1,000+ performance signals per asset, into messaging, segmentation, and media decisions.</li>
      </ul>
    </div>
  </article>
  <article class="entry" style="--c:var(--sun)">
    <div class="logo has-img"><img src="images/logo-kantar.png" alt="Kantar logo"></div>
    <div>
      <span class="when">2022 – 2024</span>
      <h2>Client Leadership Manager → Consultant, Brand Guidance &amp; Strategy</h2>
      <p class="where">Kantar · New York, NY</p>
      <ul>
        <li>Turned brand equity and customer perception data into market-specific growth strategies for a global tech company's marketing organization.</li>
        <li>Led 14+ customer and merchant insight initiatives across APAC, EMEA, and Canada, shaping incentive design and positioning.</li>
        <li>Managed 35+ marketing effectiveness engagements for Fortune 500 clients, delivering $2.8M in revenue.</li>
        <li>Delivered 70+ executive-level recommendations a year on campaigns from $1M to $50M+ in spend.</li>
        <li><a href="https://www.credential.net/c148b7a5-beac-4953-873c-b2cd26478754" target="_blank" rel="noopener">Goldstar Achiever, 2023</a>: one of 47 chosen worldwide from 500+ applicants for Kantar's annual program for emerging talent, with leadership challenges, exclusive events with regional leadership, and one-on-one mentoring from a senior leader. I presented my final ESG project to Kantar's CEO of North America and graduated with an honorable mention for North America.</li>
      </ul>
    </div>
  </article>
  <article class="entry" style="--c:var(--mint)">
    <div class="logo has-img"><img src="images/logo-tapresearch.png" alt="TapResearch logo"></div>
    <div>
      <span class="when">2020 – 2022</span>
      <h2>Research Associate → Account Manager → Senior Customer Success Manager</h2>
      <p class="where">TapResearch · Menlo Park, CA</p>
      <ul>
        <li>Built the customer success playbook for a newly launched brand-tracking product. Sales doubled.</li>
        <li>Grew a national bread brand's insights program 250% in contract value at renewal.</li>
        <li>Grew portfolio revenue 40% in six months across 25+ accounts.</li>
      </ul>
    </div>
  </article>
  <article class="entry" style="--c:var(--pink)">
    <div class="logo has-img"><img src="images/logo-northeastern.png" alt="Northeastern University seal"></div>
    <div>
      <h2>BA, Communication Studies, Cum Laude</h2>
      <p class="where">Northeastern University · Boston, MA</p>
    </div>
  </article>
</div>

<section class="resume-dl">
  <p>Prefer the one-page version?</p>
  <div class="dl-menu">
    <button type="button" class="dl-btn" aria-expanded="false" aria-controls="dl-list">Download resume <svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
    <div class="dl-list" id="dl-list" hidden>
      <p class="dl-ask">Which one?</p>
      <a href="Vanessa-Gershbein-Resume-Brand-Marketing.pdf" download>Brand marketing <span aria-hidden="true">↓</span></a>
      <a href="Vanessa-Gershbein-Resume-Product-Marketing.pdf" download>Product marketing <span aria-hidden="true">↓</span></a>
    </div>
  </div>
</section>
<script>
document.querySelectorAll('.dl-menu').forEach(function (m) {
  var btn = m.querySelector('.dl-btn'), list = m.querySelector('.dl-list');
  function set(open) { list.hidden = !open; btn.setAttribute('aria-expanded', open); m.classList.toggle('open', open); }
  btn.addEventListener('click', function () { set(list.hidden); if (!list.hidden) list.querySelector('a').focus(); });
  document.addEventListener('click', function (e) { if (!m.contains(e.target)) set(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !list.hidden) { set(false); btn.focus(); } });
  m.addEventListener('focusout', function (e) { if (e.relatedTarget && !m.contains(e.relatedTarget)) set(false); });
  list.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setTimeout(function () { set(false); }, 150); }); });
});
</script>
""")

# ---------- SELECTED WORK ----------
page("work.html", "Vanessa's Selected Work", "work", body="""
<section class="page-title">
  <h1>The projects I still <span class="hl">bring up at dinner.</span></h1>
  <p>A few I'm proudest of, grouped by the kind of work.</p>
</section>
<script src="quiz.js" defer></script>
<section class="proj-section work-group" aria-labelledby="brand-h">
  <h2 id="brand-h"><span class="dot"></span>Brand and customer strategy</h2>
  <div class="stack two">
    <article class="entry" style="--c:var(--sun)">
      <div class="logo has-img"><img src="images/logo-kantar.png" alt="Kantar logo" width="64" height="64"></div>
      <div class="body">
        <span class="when">Kantar · Enterprise tech</span>
        <h3>Taking a tech giant's brand pulse</h3>
        <p class="result"><b>Result</b> $3.6M in annual revenue, and a growth plan for each market.</p>
        <p>A global enterprise tech company needed to know how its brand was landing, market by market. Using quarterly brand health tracking, I analyzed brand equity and customer perception data with Tableau and statistical models, then turned the findings into market-specific growth strategies that guided where the company invested.</p>
      </div>
    </article>
    <article class="entry" style="--c:var(--pink)">
      <div class="logo has-img"><img src="images/logo-kantar.png" alt="Kantar logo" width="64" height="64"></div>
      <div class="body">
        <span class="when">Kantar · Payments</span>
        <h3>Why merchants should want these cardholders</h3>
        <p class="result"><b>Result</b> $1M in revenue. The findings shaped sales incentives and positioning.</p>
        <p>A global payments company needed to prove its cardholders were worth courting. Across 14+ research reports in three regions, I identified what drives how merchants see the value of these cardholders.</p>
      </div>
    </article>
    <article class="entry" style="--c:var(--mint)">
      <div class="logo has-img"><img src="images/logo-swayable.png" alt="Swayable logo" width="64" height="64"></div>
      <div class="body">
        <span class="when">Swayable · Outdoor retail</span>
        <h3>Designing a loyalty program people want to join</h3>
        <p class="result"><b>Result</b> Settled the program's name, its incentives, and how to position the credit card.</p>
        <p>An outdoor retailer was launching a rewards program that had to feel like the brand, not just a points card. I helped the team go from idea to decision on visual identity, messaging, incentive structure, and positioning, including a premium credit card tier. Along the way, outdoor-themed messaging didn't build trust at the point of sign-up, so we took it out of that stage.</p>
      </div>
    </article>
  </div>
</section>
<section class="proj-section work-group" aria-labelledby="creative-h">
  <h2 id="creative-h"><span class="dot"></span>Creative testing</h2>
  <div class="stack two">
    <article class="entry" style="--c:var(--cobalt)">
      <div class="logo has-img"><img src="images/logo-swayable.png" alt="Swayable logo" width="64" height="64"></div>
      <div class="body">
        <span class="when">Swayable · Food</span>
        <h3>Fixing an ad before it was made</h3>
        <p class="result"><b>Result</b> Aided brand awareness up almost 10 points on the finished ad.</p>
        <p>A Mexican food brand was about to produce an awareness ad built around a grandmother's wisdom. Before they spent money on production, I tested the storyboard and presented the results to the brand and its creative agency together. Younger audiences, especially millennial moms, loved it. Older viewers were more hesitant.</p>
        <div class="quiz" data-answer="brand">
          <p class="quiz-q">Your turn. People liked the ad. What was holding it back?</p>
          <div class="quiz-opts"><button type="button" data-pick="brand">They couldn't tell which brand it was for</button><button type="button" data-pick="story">The story was confusing</button></div>
          <p class="quiz-result"><strong class="quiz-verdict"></strong> Viewers weren't connecting the ad to the brand. I recommended a watermark and more product moments throughout, and the agency made the changes.</p>
        </div>
      </div>
    </article>
    <article class="entry" style="--c:var(--sun)">
      <div class="logo has-img"><img src="images/logo-swayable.png" alt="Swayable logo" width="64" height="64"></div>
      <div class="body">
        <span class="when">Swayable · Breakfast bread</span>
        <h3>Does a celebrity actually pay off?</h3>
        <p class="result"><b>Result</b> Everyday people beat the celebrity on brand favorability.</p>
        <p>A breakfast bread brand wanted to know if star power was worth the talent spend. I tested two versions of the same ad with 5,000+ viewers: one starring a celebrity, one with everyday people.</p>
        <div class="quiz" data-answer="why" data-reveal>
          <p class="quiz-q">Your turn. Why do you think everyday people won? Guess, then check.</p>
          <div class="quiz-opts"><button type="button" data-pick="why">Show me why</button></div>
          <p class="quiz-result"><strong class="quiz-verdict"></strong> It felt more relatable, and viewers didn't need a celebrity to get the joke.</p>
        </div>
      </div>
    </article>
    <article class="entry" style="--c:var(--tomato)">
      <div class="logo has-img"><img src="images/logo-swayable.png" alt="Swayable logo" width="64" height="64"></div>
      <div class="body">
        <span class="when">Swayable · Baking</span>
        <h3>Three rounds to the perfect Friday night</h3>
        <p class="result"><b>Result</b> Narrowed a broad family idea to the one occasion with the strongest purchase consideration.</p>
        <p>A major baking brand needed a campaign built on a real family moment. I ran three rounds of category and occasion research, each building on the last, so the team could build creative around one specific moment.</p>
        <div class="quiz" data-answer="reveal" data-reveal>
          <p class="quiz-q">Your turn. Picture the winning family moment, then check.</p>
          <div class="quiz-opts"><button type="button" data-pick="reveal">Show me the winner</button></div>
          <p class="quiz-result"><strong class="quiz-verdict"></strong> A nostalgic young family breaking free together on a Friday night.</p>
        </div>
      </div>
    </article>
    <article class="entry" style="--c:var(--pink)">
      <div class="logo has-img"><img src="images/logo-swayable.png" alt="Swayable logo" width="64" height="64"></div>
      <div class="body">
        <span class="when">Swayable · Streaming</span>
        <h3>Which teaser makes people hit play?</h3>
        <p class="result"><b>Result</b> A clear winner on intent to watch, plus a test design the team could reuse for new creative.</p>
        <p>A premium streaming network had two teasers for a new original series: one told the story of the crime empire at its center, the other focused on the stars and their characters' personal development. I ran a randomized controlled test with 1,000+ viewers per ad and walked the team through the results.</p>
        <div class="quiz" data-answer="story">
          <p class="quiz-q">Your turn. Which teaser drove more intent to watch?</p>
          <div class="quiz-opts"><button type="button" data-pick="story">The crime empire story</button><button type="button" data-pick="other">The stars' personal journeys</button></div>
          <p class="quiz-result"><strong class="quiz-verdict"></strong> The crime empire story won: higher intent to watch, more urgency to watch right away, and broader appeal across audiences.</p>
        </div>
      </div>
    </article>
  </div>
</section>
<section class="proj-section work-group" aria-labelledby="product-h">
  <h2 id="product-h"><span class="dot"></span>Product and go-to-market</h2>
  <div class="stack two">
    <article class="entry" style="--c:var(--sun)">
      <div class="logo has-img"><img src="images/logo-swayable.png" alt="Swayable logo" width="64" height="64"></div>
      <div class="body">
        <span class="when">Swayable · Product</span>
        <h3>Turning client complaints into a feature</h3>
        <p class="result"><b>Result</b> Shipped in one development cycle, and sales started using it as a selling point.</p>
        <p>Clients kept asking for an easier way to export and share research results with their teams, but nobody had made it a product priority. I went back through my client conversations, found an export issue in roughly 30% of them, and brought that case to product and engineering. I worked with engineering on the requirements, stayed the bridge between clients and the build, and helped test and roll it out. Client satisfaction improved.</p>
      </div>
    </article>
    <article class="entry" style="--c:var(--tomato)">
      <div class="logo has-img"><img src="images/logo-salesvu.png" alt="SalesVu logo" width="64" height="64"></div>
      <div class="body">
        <span class="when">McCombs+ · Restaurant tech</span>
        <h3>Taking restaurant tech into Mexican restaurants</h3>
        <p class="result"><b>Status</b> In progress, fall 2026.</p>
        <p>Building the go-to-market plan for an AI restaurant-tech startup entering a new segment: who to target and what to say to win them. Yes, the research involves tacos.</p>
      </div>
    </article>
  </div>
</section>
<section class="proj-section work-group" aria-labelledby="media-h">
  <h2 id="media-h"><span class="dot"></span>Media effectiveness</h2>
  <div class="stack two">
    <article class="entry" style="--c:var(--mint)">
      <div class="logo has-img"><img src="images/logo-kantar.png" alt="Kantar logo" width="64" height="64"></div>
      <div class="body">
        <span class="when">Kantar · Financial services</span>
        <h3>Where should a financial brand spend its next ad dollar?</h3>
        <p class="result"><b>Result</b> A clear roadmap for how often each audience needs to see the ads, and which channels to optimize.</p>
        <p>A national financial services company wanted to know which channels were earning their budget. I ran a cross-media effectiveness study that helped optimize its media buying plan. It showed that how often people saw the ads mattered more in some channels than others, and it shed light on how different audience segments see the value of working with a financial advisor.</p>
      </div>
    </article>
    <article class="entry" style="--c:var(--cobalt)">
      <div class="logo has-img"><img src="images/logo-kantar.png" alt="Kantar logo" width="64" height="64"></div>
      <div class="body">
        <span class="when">Kantar · B2B software</span>
        <h3>When the results are bad news</h3>
        <p class="result"><b>Result</b> The marketing team used the readout to refine its future campaigns.</p>
        <p>A B2B software company had just rebranded two products and wanted to know how the campaign landed with tech decision-makers. The results came back negative across the board. Instead of sugarcoating it, I cut the data many ways, looking at brand equity, message association, and brand relationship separately to find what was landing and what wasn't, then built the report around clear fixes for the next campaign.</p>
      </div>
    </article>
  </div>
</section>
"""
)

# ---------- WHAT I'VE MADE (hub) ----------
page("made.html", "What Vanessa Made", "made", body="""
<section class="page-title">
  <h1>Things I made when <span class="hl">nobody was paying me to.</span></h1>
  <p>Film photos, side projects and a learning hub. Pick one.</p>
</section>
<section class="explore" aria-label="What I've Made">
  <div class="blocks three">
    <a class="block has-img" href="photography.html" style="--c:var(--sun)">
      <img class="block-img" src="images/show-room.jpg" alt="" loading="lazy">
      <h2>Photography</h2>
      <p>My creative passion. Shooting film sharpens how I observe the world, and I curated a gallery show for my Brooklyn film club.</p>
      <span class="go">See the photos →</span>
    </a>
    <a class="block has-img" href="projects.html" style="--c:var(--mint)">
      <img class="block-img" src="images/jewelry.jpg" alt="" loading="lazy">
      <h2>Projects &amp; Builds</h2>
      <p>I love pushing myself to try new things, from building with AI to volunteering and creative side projects.</p>
      <span class="go">Take a look →</span>
    </a>
    <a class="block has-img" href="/learn/" style="--c:var(--pink)">
      <img class="block-img" src="images/learning-hub.svg" alt="" loading="lazy">
      <h2>Learning Hub</h2>
      <p>As I explore different career paths, I'm building a learning hub for each role I'm curious about: product marketing, product management and brand.</p>
      <span class="go">Start learning →</span>
    </a>
  </div>
</section>
""")

MADE_BACK = ("made.html", "Back to What I've Made")

# ---------- PHOTOGRAPHY ----------
page("photography.html", "Vanessa's Photography", "made", back=MADE_BACK, body="""
<section class="page-title calm">
  <h1>I see the world <span class="hl">36 frames at a time.</span></h1>
  <div class="prose">
    <p>Give me a camera and I'll notice the light on a wall you've walked past a hundred times. Every frame is a choice about what matters and what gets cropped out. Photography keeps my eyes fresh.</p>
  </div>
</section>

<section class="show-wrap" aria-labelledby="show-h">
  <h2 id="show-h" class="label">The gallery show · Mews Art Gallery</h2>
  <div class="show-grid">
    <div class="show-item"><img src="images/show-room.jpg" alt="Opening night of the film club show, a crowded gallery with a pink paper lantern and prints on the walls" loading="lazy"></div>
    <div class="show-item"><video data-src="images/show-video.mp4" poster="images/show-video-poster.jpg" preload="none" muted loop playsinline aria-label="Short video walking through the crowded gallery at the opening"></video></div>
    <div class="show-item"><img src="images/show-tv.jpg" alt="An old television playing the club's photo archive, surrounded by photo books on the floor" loading="lazy"></div>
  </div>
  <p class="show-note">I curated 35+ works for the show, representing one year of work from our film club, a group of practicing photographers still learning to call themselves artists. Each month brought a new theme and film stock, from double exposures and diptychs to strangers and maximalism. Visitors lounged in our recreated living room while our photo archive played on an old TV. Framed prints sold for $50 each, and we raised $1,000+ for Wide Rainbow, an after-school art program in under-resourced&nbsp;neighborhoods.</p>
</section>

<section class="gallery-wrap" aria-labelledby="photos-h">
  <h2 id="photos-h" class="label">My photos</h2>
  <div class="gallery">
    <figure class="g-item"><div class="g-shot"><img src="images/photo-tea.jpg" alt="Overhead shot of hands holding a teacup at a table set for dolls, on a green botanical tablecloth" width="1400" height="1007" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-beach.jpg" alt="Silhouette of a woman and a little girl with a pink bow on the beach at sunset" width="928" height="1400" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-mirror.jpg" alt="A woman seen from behind, her face reflected in a yellow hand mirror in afternoon light" width="928" height="1400" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-bubbles.jpg" alt="Kids chasing giant soap bubbles on a city street" width="928" height="1400" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-laundry.jpg" alt="A red sheet drying on a line against a weathered white building, a child peeking from a window" width="928" height="1400" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-creek.jpg" alt="A creek winding through snow-covered woods" width="928" height="1400" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-sled.jpg" alt="A kid on a blue sled framed through a hole in the snow" width="1400" height="928" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-wall.jpg" alt="Two people walking past, seen through a hole in a weathered concrete wall with exposed rebar" width="722" height="1089" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-park.jpg" alt="A couple standing in a leafy city park at dusk, tall buildings behind the trees" width="722" height="1089" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-teacup.jpg" alt="A woman in a green sweater and pearls holding a floral teacup, giving the camera a knowing look" width="722" height="1089" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-gallery.jpg" alt="A dark hallway opening onto a blurred, glowing gallery room" width="722" height="1089" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-hillside.jpg" alt="A woman lying back against a rock in tall green grass, sun and shadow on her face" width="928" height="1400" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-phone-glow.jpg" alt="A face lit by a phone screen in a dark room, surrounded by curly hair" width="1400" height="928" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-tree.jpg" alt="A pale tree trunk covered in carved initials beside the water" width="928" height="1400" loading="lazy"></div></figure>
    <figure class="g-item"><div class="g-shot"><img src="images/photo-runners.jpg" alt="Runners mid-stride on sunlit pavement, their long shadows stretching behind them" width="1400" height="928" loading="lazy"></div></figure>
  </div>
</section>
<script src="gallery.js" defer></script>
""")

# ---------- BUILT WITH CLAUDE (hidden for now) ----------
# ---------- PROJECTS ----------
page("projects.html", "Projects and Builds · Vanessa Gershbein", "made", back=MADE_BACK, body="""
<section class="page-title">
  <h1>I like trying things <span class="hl">I don't know how to do yet.</span></h1>
  <p>This is where I push myself, from building with AI to giving back.</p>
</section>

<section class="proj-section" aria-labelledby="ai-h">
  <h2 id="ai-h"><span class="dot" style="--c:var(--cobalt)"></span>Built with AI</h2>
  <div class="proj-grid fit">
    <article class="proj-card" style="--c:var(--cobalt)"><span class="when">Website · Sept 2026</span><h3>This website</h3><p>Designed and built with Claude, starting from two sites I admired. I wrote the copy, chose the look, and shipped it.</p></article>
  </div>
</section>

<section class="proj-section" aria-labelledby="creative-h">
  <h2 id="creative-h"><span class="dot" style="--c:var(--tomato)"></span>Creative</h2>
  <div class="proj-grid">
    <article class="proj-card has-photo" style="--c:var(--tomato)"><img src="images/jewelry.jpg" alt="Rows of handmade resin earrings with pressed flowers laid out on a mirrored tray" width="900" height="1200" loading="lazy"><div class="proj-text"><span class="when">Local markets</span><h3>Resin jewelry</h3><p>I design and pour resin jewelry with pressed flowers and have sold it at local markets. Ask me about my favorite piece!</p></div></article>
  </div>
</section>

<section class="proj-section" aria-labelledby="give-h">
  <h2 id="give-h"><span class="dot" style="--c:var(--sun)"></span>Giving back</h2>
  <ul class="give-list">
    <li><strong>Volunteer swim coach</strong><span>Keens</span><span class="yrs">2025 – 2026</span></li>
    <li><strong>Operations</strong><span>Artist Talk on Art</span><span class="yrs">2023 – 2025</span><p class="give-note">Every week I helped host and publish panel discussions where senior artists talked about their work. The series is archived at the Smithsonian's Archives of American Art.</p></li>
    <li><strong>Community Outreach Liaison</strong><span>Kantar</span><span class="yrs">2022 – 2023</span><p class="give-note">Organized community service events for the New York office, from volunteer days with Encore to clothing and food drives. I also co-created Lunch with a Leader, informal lunches that connected analysts and directors with visiting leaders. It became a monthly series that kept going after I left.</p></li>
    <li><strong>Marketing Specialist</strong><span>50:50 Startup</span><span class="yrs">2020 – 2021</span><p class="give-note">Helped fundraise for and promote a global entrepreneurship program that brings together Israeli Arabs, Jews, and Palestinians to build equally owned tech startups.</p></li>
  </ul>
</section>
""")

# ---------- AT MCCOMBS ----------
page("mba.html", "Vanessa at McCombs", "mba", body="""
<section class="page-title">
  <h1>Two years to learn how to <span class="hl">make the call.</span></h1>
  <p>I'm a first-year MBA at UT Austin McCombs, focused on marketing (Class of 2028).</p>
</section>

<section class="proj-section honors" aria-labelledby="honors-h">
  <h2 id="honors-h"><span class="dot" style="--c:var(--sun)"></span>Honors</h2>
  <div class="proj-grid fit">
    <article class="proj-card" style="--c:var(--cobalt)"><span class="when">Merit scholarship</span><h3><a href="https://www.mccombs.utexas.edu/graduate/mba/full-time-mba/tuition-financial-aid/hildebrand-scholars/" target="_blank" rel="noopener">Hildebrand Scholar</a></h3><p>A full-tuition merit scholarship.</p></article>
    <article class="proj-card" style="--c:var(--cobalt)"><span class="when">Fellowship</span><h3>Forté Fellow</h3><p>A fellowship for women in business. Read about the <a href="forte.html">Forté MBA Leadership Conference</a>.</p></article>
    <article class="proj-card" style="--c:var(--cobalt)"><span class="when">Fellowship</span><h3><a href="https://www.turnermiint.org/" target="_blank" rel="noopener">MIINT Fellow</a></h3><p>Turner MBA Impact Investing Network &amp; Training. Selected as 1 of 5 fellows for a competitive, year-long global program focused on impact investment sourcing, due diligence, and investment recommendations.</p></article>
    <article class="proj-card" style="--c:var(--cobalt)"><span class="when">Selective program</span><h3><a href="https://www.mccombs.utexas.edu/centers-initiatives/center-for-customer-insight-and-marketing-solutions/marketing-fellows/" target="_blank" rel="noopener">Marketing Fellow</a></h3><p>Selected for McCombs' program built to develop elite marketing talent. Fellows go deeper than the core MBA, taking on company-sponsored consulting projects alongside a focused marketing curriculum.</p></article>
    <article class="proj-card" style="--c:var(--cobalt)"><span class="when">Selective program</span><h3><a href="https://www.mccombs.utexas.edu/graduate/mba/full-time-mba/student-experience/fellows-groups-and-funds/golub-capital-board-fellows/" target="_blank" rel="noopener">Golub Capital Board Fellow</a></h3><p>Selected for McCombs' nonprofit board program. Fellows spend a year as non-voting board members of a local nonprofit and lead a strategic project on one of its key challenges.</p></article>
  </div>
</section>

<section class="proj-section spotlight" aria-labelledby="hands-h">
  <h2 id="hands-h"><span class="dot" style="--c:var(--tomato)"></span>Hands-on work</h2>
  <div class="proj-grid fit">
    <article class="proj-card" style="--c:var(--tomato)"><span class="when">McCombs+ practicum · Fall 2026</span><h3>Go-to-market for an AI restaurant-tech startup</h3><p>A semester-long client project building the plan to enter the Mexican-restaurant segment: who to target and what to say. More on my <a href="work.html">Selected Work</a> page.</p></article>
  </div>
</section>

<section class="proj-section recaps" aria-labelledby="trek-h">
  <h2 id="trek-h"><span class="dot" style="--c:var(--cobalt)"></span>What I'm learning</h2>
  <div class="proj-grid fit">
    <a class="proj-card trek-link" href="pterrys.html" style="--c:var(--cobalt)"><span class="when">Nonprofit Board Fellows · Dec 2, 2026</span><h3>When giving back is the business model</h3><p>P. Terry's founders on caring for employees first, giving away the busiest day, and locking their values into the company.</p><span class="go">Read the recap →</span></a>
    <a class="proj-card trek-link" href="yellowbird.html" style="--c:var(--cobalt)"><span class="when">Yellowbird Founder Talk · Dec 1, 2026</span><h3>Hot takes from Yellowbird's founder</h3><p>George Milton on why a brand for everybody goes nowhere, why a new flavor isn't innovation, and why most opportunities should be a no.</p><span class="go">Read the recap →</span></a>
    <a class="proj-card trek-link" href="tomorrowx.html" style="--c:var(--cobalt)"><span class="when">TomorrowX Summit · Nov 17 – 18, 2026</span><h3>Is the AI boom built on borrowed time?</h3><p>The financial tensions behind the AI boom, from bubble fears and chip depreciation to who pays for the power.</p><span class="go">Read the recap →</span></a>
    <a class="proj-card trek-link" href="kenvue.html" style="--c:var(--cobalt)"><span class="when">Kenvue DFML Summit · Nov 4 – 5, 2026</span><h3>What Kenvue taught me about the tensions in brand management</h3><p>Two days at Kenvue's Developing Future Marketing Leaders Summit, and the tradeoffs every brand manager learns to balance.</p><span class="go">Read the recap →</span></a>
    <a class="proj-card trek-link" href="trek.html" style="--c:var(--cobalt)"><span class="when">Tech Trek · Sept 24 – 25, 2026</span><h3>What I learned on the McCombs Tech Trek</h3><p>Two days with Adobe, Visa, Google, and more, and what shifted in how I think about marketing.</p><span class="go">Read the recap →</span></a>
    <a class="proj-card trek-link" href="camp.html" style="--c:var(--cobalt)"><span class="when">Marketing Camp · Sept 18, 2026</span><h3>What Marketing Camp taught me about insight</h3><p>Marketing leaders from CPG, fast food, tech, and gaming, plus a live KFC case where my team placed third.</p><span class="go">Read the recap →</span></a>
    <a class="proj-card trek-link" href="forte.html" style="--c:var(--cobalt)"><span class="when">Forté · June 26 – 27, 2026</span><h3>My MBA started before day one</h3><p>Two days in Atlanta at the Forté MBA Leadership Conference: exploring career paths, building recruiting skills, and meeting my McCombs classmates.</p><span class="go">Read the recap →</span></a>
  </div>
</section>

<section class="proj-section clubs" aria-labelledby="clubs-h">
  <h2 id="clubs-h"><span class="dot" style="--c:var(--mint)"></span>Where you'll find me</h2>
  <div class="club-chips">
    <span class="chip" style="--c:var(--mint)">Graduate Marketing Network</span>
    <span class="chip" style="--c:var(--mint)">Tech Club</span>
    <span class="chip" style="--c:var(--mint)">Graduate Women in Business</span>
    <span class="chip" style="--c:var(--mint)">Graduate Consulting Group</span>
  </div>
</section>
""")

# ---------- TECH TREK BLOG ----------
page("trek.html", "Tech Trek Recap · Vanessa Gershbein", "mba", back=("mba.html", "Back to At McCombs"), body="""
<article class="blog">
  <header class="page-title">
    <h1>What I learned on the <span class="hl">McCombs Tech Trek</span></h1>
    <p class="meta">Tech Trek · Sept 24 – 25, 2026</p>
  </header>

  <figure class="trek-hero"><img src="images/trek-google.jpg" alt="Our McCombs Tech Trek group throwing up Hook 'em Horns in front of the Google sign" width="1600" height="960"></figure>

  <div class="post">
    <p class="hook">The biggest thing I took away from the Tech Trek was how to think like a marketer inside a tech company.</p>
    <p>In September I joined the McCombs Tech Trek: two days of sessions with teams at Adobe, Visa, and Google, an AI startup founder, and the Quantum in Business Conference (QIB).</p>

    <h2>One company, two kinds of marketing</h2>
    <p>I'd assumed a company picks one growth strategy and everyone rows in the same direction. Then we heard how a single portfolio can be racing to grow monthly active users (MAU) while still protecting annual recurring revenue (ARR). The first goal is won by removing friction everywhere: easy onboarding, broad reach, convert later. The second is won by serving the people who already value the product most. Now when I look at a launch, the first thing I ask is which of those two games it's playing.</p>

    <h2>What they said about AI and interviews</h2>
    <p>One speaker told us interviews are moving toward "show me what you built," and that the people getting ahead keep pushing AI one step past what it does by default. In another session, the advice was to stay in the driver's seat and check everything AI gives you. Both are part of why I built <a href="projects.html">this website</a> with AI.</p>

    <h2>Thirty minutes with a CFO</h2>
    <p>One panel said the skill they value most is being able to brief a senior leader, like a CFO, in thirty minutes. I related to that, because it's the hardest part of research work: choosing what to leave out so the recommendation is easy to act on.</p>

    <h2>An AI founder on planning for failure</h2>
    <p>An AI founder said most builders are optimists, and it shows: products get designed for the ideal customer on the ideal day. Real customers are messier. Their answer was to think about how something fails before celebrating how it works, a mindset they traced to Andy Grove's <i>Only the Paranoid Survive</i>. Marketing plans can fall into the same trap when they're built around the ideal customer.</p>

    <h2>What recruiters notice</h2>
    <p>Recruiters said they can tell quickly who is serious about a company. The habits they described were practical: read the latest quarterly report and use AI to decode the confusing parts, compare where a company is hiring with where it's investing, watch a demo before talking about a product, and ask alumni for fifteen minutes. Most will say yes, and some know about roles that aren't posted yet.</p>

    <p>As someone switching careers myself, I liked hearing how many panelists had started out in journalism, teaching, or public accounting.</p>
<div class="trek-photos">
      <img src="images/trek-heic.jpg" alt="Me in front of the Visa sign" width="1200" height="1600" loading="lazy">
      <img src="images/trek-wall.jpg" alt="Me in front of a glowing red light wall during the trek" width="1094" height="1600" loading="lazy">
      <img src="images/trek-group.jpg" alt="The trek group in front of the same glowing light wall" width="1600" height="1172" loading="lazy">
    </div>

    <p>Thank you to every speaker for being so honest with us, and to the McCombs community that made the trek happen!</p>
  </div>
</article>
""")

# ---------- MARKETING CAMP BLOG ----------
page("camp.html", "Marketing Camp Recap · Vanessa Gershbein", "mba", back=("mba.html", "Back to At McCombs"), body="""
<article class="blog">
  <header class="page-title">
    <h1>What Marketing Camp taught me about <span class="hl">insight</span></h1>
    <p class="meta">Marketing Camp · Sept 18, 2026</p>
  </header>

  <div class="post">
    <p class="hook">I spent six years handing insights to marketers. At Marketing Camp, I finally got to hear what the best ones do with them.</p>
    <p>In September I spent a day at the McCombs Marketing Camp. We heard from a panel of marketers in B2B tech, gaming, beverages, and a sustainability startup, a veteran marketing executive from snacks and fast food, and the head of marketing at a pasture-raised egg brand. The day ended with a live KFC case.</p>

    <h2>A snack launch that started with a magazine article</h2>
    <p><img class="wrap-img right" src="images/camp-2.jpg" alt="A speaker on the main stage at McCombs Marketing Camp" width="750" height="1000">The executive told the story of a snack launch that began with a magazine article. Parents wanted more whole grains, and their kids didn't want the taste. That tension became a product the company rejected five times internally before it launched and grew into a major line. Later, at two fast-food chains, the same pattern repeated: a sharp insight first, then the creative. His advice was to go sit with your own data before you ask for a big research budget. As someone who has spent years on the research side, I loved hearing a senior leader say that the best insights often come from digging into the data.</p>

    <h2>How a pasture-raised egg brand positions itself</h2>
    <p>The egg brand's marketing leader defined marketing as "getting people to think differently in order to generate demand," and was firm that positioning has to come from truth, not a brainstorm. The brand prints the name of the farm on every carton of its pasture-raised eggs and links to a video of it, proof that competitors can't easily copy. When the brand faced a wave of misinformation online, the team didn't fight back. They checked the facts, found that most critics weren't even customers, answered sincere questions directly, and watched sentiment recover. As she put it, "You exist in the woods. The storms are always coming."</p>

    <h2>Moving fast without breaking the brand</h2>
    <p>The panel kept coming back to one tension: how to move fast enough to stay relevant without chipping away at the brand. Their answer was clear brand guardrails. When everyone knows exactly what the brand stands for, teams and agencies can act on a social moment the same day without escalating every call, and save the slower, careful work for things that last, like packaging or a major campaign.</p>
    <p>A beverage marketer showed what that clarity looks like across a whole portfolio. Each brand owns a different occasion, like a quiet night in versus a social gathering. That keeps the brands from competing with each other. As one panelist put it, much of leadership is deciding what not to do.</p>

    <h2>What a good brief and a good AI prompt have in common</h2>
    <p>The egg brand's marketing leader pointed out that a great brief spells out the problem, the behavior you want to change, and the core insight, which is also what makes a good AI prompt. One executive described AI as a way to get to 85% of an answer faster, then check everything, because it will confidently get things wrong. Another speaker warned that presenting AI-generated work you don't understand gets exposed the moment someone asks a question.</p>

    <h2>The KFC case</h2>
    <p>The day ended with a live brand strategy case from KFC. My team had one hour to prepare and five minutes to present to a panel of judges, who dropped into our room halfway through to test our thinking.</p>
    <p><img class="wrap-img left" src="images/camp-1.jpg" alt="My team working on the KFC case in a breakout room" width="750" height="1000">With no time to perfect anything, we had to pick a direction early, use frameworks as scaffolding, and answer as brand managers rather than as customers. When the judges came by with questions, we had to explain our reasoning on the spot. I learned how much of presenting with confidence comes from being clear on your one big idea, so you can think on your feet when the questions come.</p>
    <div class="quiz" data-answer="3">
      <p class="quiz-q">Your turn. Where do you think my team placed?</p>
      <div class="quiz-opts"><button type="button" data-pick="1">First</button><button type="button" data-pick="2">Second</button><button type="button" data-pick="3">Third</button></div>
      <p class="quiz-result"><strong class="quiz-verdict"></strong> Third! A podium finish on one hour of prep.</p>
    </div>
    <script src="quiz.js" defer></script>

    <p>Nearly every speaker ended on the same advice: stay curious, and build relationships while you're still in school. I left energized! It made me feel like six years on the research side was a head start.</p>
  </div>
</article>
""")

# ---------- KENVUE BLOG ----------
page("kenvue.html", "Kenvue DFML Summit · Vanessa Gershbein", "mba", back=("mba.html", "Back to At McCombs"), body="""
<article class="blog">
  <header class="page-title">
    <h1>What Kenvue taught me about the <span class="hl">tensions in brand management</span></h1>
    <p class="meta">Kenvue DFML Summit · Nov 4 – 5, 2026</p>
  </header>

  <figure class="trek-hero"><img src="images/kenvue-group.jpg" alt="Our group of MBA students smiling in front of the Kenvue building" width="1600" height="1200"></figure>

  <div class="post">
    <p class="hook">I came home from Kenvue with a list of tradeoffs every brand manager has to balance.</p>
    <p>In November I flew to New Jersey for Kenvue's Developing Future Marketing Leaders (DFML) Summit: two days at headquarters with MBA students from several schools, just days after Kenvue officially became part of Kimberly-Clark. Across panels, case studies, and coffee chats, the leaders kept coming back to the same tensions.</p>

    <h2>A company that invests in leaders before it hires them</h2>
    <p>DFML itself impressed me most! Weeks before we arrived, the team ran a case interview prep session to get us ready. At the summit, each of us got a one-on-one with an associate brand manager buddy, an honest real-talk panel with current ABMs, and mock interview prep. The whole program is built to break down barriers into brand management. They bring people in before any offers are made, so everyone leaves with sharper skills and a network across schools, whether or not they end up joining.</p>
    <p>Two of the panelists had come through DFML themselves, and one of the leaders we heard from started as an associate brand manager intern and now leads sales for a whole business unit. They described a culture where development conversations start in your first month, new ABMs get boot camps from day one, managers map your skill gaps and push for your next rotation, and stretch assignments are normal. In the middle of a huge merger, this team still made time to invest in people who don't work there yet.</p>

    <h2>Your brand vs. the retailer's category</h2>
    <p>Retailers don't care if your brand wins. They care if their category grows. So every pitch has to prove it brings in new shoppers, gets people using more, or gets them trading up. Even with AI shopping on the rise, most sales still happen in stores, so one rocky retailer relationship can sink a year.</p>

    <h2>Growth vs. cannibalization</h2>
    <p>Every new product, pack size, or bundle has to pass one filter first: is it incremental, or will it just pull sales from the brand's own shelf? A two-pack can look like a win and quietly shrink the single. These are the research questions I've been asking for six years, and it was so fun to see how much brand decisions depend on them!</p>

    <h2>One global idea vs. many local markets</h2>
    <p>Global teams own the big idea, and local teams make it work in their market and channels. Language is the hardest part, because a claim that works in one country can fall flat in another. The work has to make sense in every market at once.</p>

    <h2>Moving fast vs. committing big</h2>
    <p>One leader sorted decisions into one-way and two-way doors. A digital test can fail fast and pivot. A TV campaign commits millions, so you get alignment first.</p>

    <h2>Reach vs. trust</h2>
    <div class="quiz" data-answer="3">
      <p class="quiz-q">Quick guess. Who moves an over-the-counter brand the most?</p>
      <div class="quiz-opts"><button type="button" data-pick="1">A creator with millions of followers</button><button type="button" data-pick="2">A big TV campaign</button><button type="button" data-pick="3">Your doctor</button></div>
      <p class="quiz-result"><strong class="quiz-verdict"></strong> Your doctor! The panel called doctor recommendations an annuity: slow to build, and they keep paying out.</p>
    </div>
    <script src="quiz.js" defer></script>
    <p>The panel on marketing to doctors flipped how I think about influence. Health brands need both creators with big audiences and the experts who publish research and teach other doctors. Patients now walk in with answers from ChatGPT, so brands also have to make sure accurate information is what AI tools learn from.</p>

    <h2>Being seen vs. making sense</h2>
    <p>One team walked us through a music festival activation for a pain-relief brand: recharge kits, a lounge with samples and phone charging, and recovery tools for tired legs. The best feedback came from festival-goers who said the brand being there made sense. Their lesson was to start with a business problem and a real consumer tension before picking a cool execution.</p>

    <p>My favorite moment was a leader who called herself a steel umbrella: she takes the pressure from above and the heat for her team's calls, so they can take smart risks. Thank you to the DFML team and every Kenvue and Kimberly-Clark leader who gave us their time and such honest answers!</p>
  </div>
</article>
""")

# ---------- YELLOWBIRD BLOG ----------
page("yellowbird.html", "Yellowbird Founder Talk · Vanessa Gershbein", "mba", back=("mba.html", "Back to At McCombs"), body="""
<article class="blog">
  <header class="page-title">
    <h1>Hot takes from <span class="hl">Yellowbird's founder</span></h1>
    <p class="meta">CPG Club &amp; Graduate Entrepreneurship Network · Dec 1, 2026</p>
  </header>

  <figure class="trek-hero"><img src="images/yellowbird-talk.jpg" alt="George Milton speaking to a McCombs classroom under two screens showing the Yellowbird logo and a row of sauce bottles, with the event's student host standing beside him" width="1158" height="830"></figure>

  <div class="post">
    <p class="hook">Yellowbird got into Whole Foods because they cared enough to stay close to the consumer.</p>
    <p>You might ask what I mean by that. Well, co-founder George Milton put his cell number on every bottle so any customer could call him with questions or problems, because he wanted to stay close to the community buying his sauce.</p>
    <p><img class="wrap-img right" src="images/yellowbird-flyer.jpg" alt="Event flyer: Yellowbird co-founder George Milton, presented by the CPG Club and Graduate Entrepreneurship Network, Tuesday, December 1 at 4 PM in RRH 3.402" width="800" height="1200">One day the person who called was the Whole Foods regional buyer. She had been seeing the sauce everywhere. Yellowbird was sold in only five places in Austin, and they happened to be her team's lunch spots. She offered to try it in four stores. George needed three to six months to get the certifications, and when he finally called back, she told him it would be forty. That's how a sauce George and his partner Erin Link started from 150 habanero plants got into Whole Foods, where it later became the number one hot sauce brand. George told the story on December 1 at a McCombs talk hosted by the CPG Club and Graduate Entrepreneurship Network. It was the sweetest story of the afternoon. Most of the rest was hot takes.</p>

    <h2>A brand for everybody goes nowhere</h2>
    <p>George said starting with a product for everybody is "a great way to spend a bunch of money going nowhere." His version was a thousand true fans. In the early days he sold bottles out of his car behind a bar, and he asked those customers why they'd meet a stranger in a dark parking lot when any grocery store sold hot sauce. He figures their answers were worth about $100,000 of free market research.</p>
    <p>After six years in survey research, that's the part that got me. A survey tells you what people say they'd buy. A parking-lot meetup tells you what they'll go out of their way to do. When people asked why Yellowbird didn't just copy Tabasco, his answer was simple: "Tabasco already did it."</p>

    <h2>A new flavor isn't innovation</h2>
    <p>George thinks most people don't know what innovation means. Habanero mixed with bananas is still hot sauce, in his view. Yellowbird's innovation was walking into a category everyone called saturated with a brand that put produce and customers first. Erin built it around approachability, because most hot sauce felt like a dare, and a student in the room said that's exactly why she buys it! Even new flavors were tested the cheap way. George made batches of about 1,000 bottles and took them to hot sauce festivals, and only the ones people asked for again came back, which costs far less than launching a market-research idea into a thousand Krogers.</p>
    <div class="quiz" data-answer="2">
      <p class="quiz-q">Quick guess. Which ingredient did George call the hardest part of scaling Yellowbird's habanero sauce?</p>
      <div class="quiz-opts"><button type="button" data-pick="1">Vinegar</button><button type="button" data-pick="2">Carrots</button><button type="button" data-pick="3">Garlic</button></div>
      <p class="quiz-result"><strong class="quiz-verdict"></strong> Carrots! They're the first ingredient, which is why the sauce is orange. Keeping fresh carrots and peppers in supply all year, and stewing that many carrots, took a lot of equipment and engineering. He called it one of the biggest headaches of his life.</p>
    </div>
    <script src="quiz.js" defer></script>

    <h2>Most opportunities should be a no</h2>
    <p>In 2018 Yellowbird launched regionally at Walmart, a year before going national at Whole Foods, and ended up with the same bottle on two shelves across town at prices $2 or $3 apart. Then came nine Bed Bath &amp; Beyond stores in New Jersey, a deal he called ridiculous. His rule now is that "inbounds are probably a no unless it was something you already had on your list." He went further, too: "never go someplace where they're not begging you to go."</p>

    <h2>Raising money "sucks"</h2>
    <p>When the host asked about investors, his first answer was "It sucks, don't do it. Just kidding." Then he admitted it really does suck. A national retail launch can cost $1,000 to $2,000 per store, so most CPG founders need outside money, but once you have investors and a board, you've hired yourself a new boss. His advice is to prove demand first with twenty local stores or a TikTok following, then raise. He digs into that math on his podcast, <a href="https://www.buzzsprout.com/2556420" target="_blank" rel="noopener">Gross to Net</a>.</p>

    <h2>Big brands are behind on AI shopping</h2>
    <p>If he were starting a brand today, he wouldn't go retail first. TikTok and AI shopping agents are still cheap to optimize for, and the big players haven't figured them out. If Claude recommends Miracle Whip, he said, it's because the brand has been around forever, not because anyone optimized for it.</p>

    <figure class="trek-hero"><img src="images/yellowbird-group.jpg" alt="George Milton with a group of McCombs MBA students in front of the Yellowbird slide after the talk" width="1024" height="520" loading="lazy"></figure>

    <p>What surprised me most is that Yellowbird never pitched its way into Whole Foods. The buyer found the sauce at lunch, the same way every other fan had, and all George had to do was answer the phone. Thank you to George for being so candid, and to the CPG Club and Graduate Entrepreneurship Network for bringing him in!</p>
  </div>
</article>
""")

# ---------- P. TERRY'S BLOG ----------
page("pterrys.html", "P. Terry's at Board Fellows · Vanessa Gershbein", "mba", back=("mba.html", "Back to At McCombs"), body="""
<article class="blog">
  <header class="page-title">
    <h1>When giving back is the <span class="hl">business model</span></h1>
    <p class="meta">Nonprofit Board Fellows Winter Showcase · Dec 2, 2026</p>
  </header>

  <figure class="trek-hero"><img src="images/pterrys-stage.jpg" alt="Kathy Terry speaking on stage next to Patrick Terry and the two student moderators, under a slide reading A Conversation on Significance Driving Success" width="1600" height="1200"></figure>

  <div class="post">
    <p class="hook">At P. Terry's, the generosity came first and the profit followed.</p>
    <p>In July 2025, six days after the Hill Country floods, lines at some P. Terry's stretched two miles. One man paid for his lunch, waited an hour or two for it, then handed his ticket to another customer. He just wanted to be part of it. That day, all of the profit was going to the community.</p>
    <p>I heard that story in Rowling Hall on December 2. Most of my first semester at McCombs has been about making money: break-even math, price promotions, how much a new product cannibalizes the old one. Kathy and Patrick Terry spent the night explaining that their burger chain grew out of taking care of people first.</p>
    <p>The night was the <a href="https://www.mccombs.utexas.edu/graduate/mba/explore-mba-programs/golub-capital-board-fellows/" target="_blank" rel="noopener">Nonprofit Board Fellows</a> Winter Showcase, which honored this year's Fellows and their nonprofit boards. I start as a Fellow in January. The Terrys opened the first <a href="https://pterrys.com/" target="_blank" rel="noopener">P. Terry's Burger Stand</a> at South Lamar and Barton Springs in 2005, and today there are 38. It was my second founder talk in two days, after <a href="yellowbird.html">Yellowbird's George Milton</a> the night before.</p>
    <figure class="trek-hero"><img src="images/pterrys-flyer.jpg" alt="Event flyer for the Nonprofit Board Fellows Winter Showcase, featuring a conversation with P. Terry's co-founders Kathy and Patrick Terry" width="1084" height="725" loading="lazy"></figure>

    <h2>It started with the people at the counter</h2>
    <p>Kathy said they never had a business plan. After their first day open she was exhausted, and she told Patrick that "if we're gonna have any success, it was gonna be dependent on all of those employees showing up the next day." Most of what P. Terry's is known for grew out of that. When one employee's car broke down and he couldn't get to work, they lent him the money to fix it, and that turned into an interest-free loan program that still runs today. After Kathy saw an employee named Rosario head home on her birthday, every employee started getting a birthday cake.</p>
    <p>Each one started as a fix for a problem the Terrys could see because they were behind the counter every day. In my classes, benefits usually show up as a cost to manage, but for the Terrys they were how the restaurant stayed open.</p>
    <p>Sometimes the payoff is a person. Victoria's first job at P. Terry's was cleaning the dining room. She worked her way up to area director over about 11 stores and now works in accounting. About her, Kathy said, "that doesn't show up on the financial statement, but oh my God, do you feel it?"</p>

    <h2>Give away the busiest day, on purpose</h2>
    <p>One Saturday every quarter, P. Terry's gives all of that day's profit to a local nonprofit. Kathy got the idea from a table tent at another restaurant offering a percentage of one night's profits, and Patrick's answer was to pick the busiest day of the week and give all of it. He admitted he once suggested skipping a tough quarter, and Kathy reminded him they'd made a commitment. So the money goes into the budget like any other cost, and a bad quarter can't cancel it.</p>
    <div class="quiz" data-answer="3">
      <p class="quiz-q">Quick guess. How much have P. Terry's Giving Back Days donated so far?</p>
      <div class="quiz-opts"><button type="button" data-pick="1">About $300,000</button><button type="button" data-pick="2">About $1 million</button><button type="button" data-pick="3">Over $3 million</button></div>
      <p class="quiz-result"><strong class="quiz-verdict"></strong> Over $3 million! Kathy said they passed that mark just last quarter, one Saturday at a time.</p>
    </div>
    <script src="quiz.js" defer></script>
    <p>After the Hill Country floods they added an extra Giving Back Day, the one with the two-mile lines. Kathy doesn't even like calling it giving: "I think we get just as much in return as we give."</p>

    <h2>Lock it in so it outlives you</h2>
    <p><img class="wrap-img right" src="images/pterrys-slide.jpg" alt="A P. Terry's sign, shown on the event slide, telling customers that eating there supports employee profit sharing and long-term employee ownership" width="580" height="840" loading="lazy">About ten years ago, the Terrys turned down an offer to sell. In June 2026 they announced an employee ownership trust instead, along with profit sharing for employees. The trust lets them sell their equity slowly while writing their values into the company: stay independent, give back, take care of employees, keep the food affordable. That way, Kathy said, a future CEO can't come in and "cut wages and start serving frozen french fries." There's even a sign at the restaurants now telling customers their burger supports employee ownership. Every exit I'd studied was about what the founders take out. This one was about what stays in.</p>

    <h2>Inventory your access</h2>
    <p>When someone asked what MBA students can do before we have money to give, Kathy told us to "inventory your access": the rooms we can walk into, what we know, who we could introduce someone to. That's how I'm going into January. I won't be writing big checks, but I can bring time, six years of customer research, and the network McCombs gives me. If I ever run a company of my own, I want the giving built into the model from the first day, not added once there's money left over.</p>

    <figure class="trek-hero"><img src="images/pterrys-room.jpg" alt="The Rowling Hall auditorium during the conversation, with the audience in the foreground and Kathy and Patrick Terry on stage with the moderators" width="1200" height="1600" loading="lazy"></figure>

    <p>Kathy likes to tell her team, "we're in the human connection business. We actually just happen to sell good burgers." After a semester of margin math, I needed to hear that! Thank you to Kathy and Patrick, to co-presidents Austen Anderson and Andrew Orr for moderating, to Nonprofit Board Fellows at Texas McCombs, and to the Family Enterprise Club, Food &amp; Beverage Club and Graduate Entrepreneurship Network. See you in January!</p>
  </div>
</article>
""")

# ---------- TOMORROWX BLOG ----------
page("tomorrowx.html", "TomorrowX Summit · Vanessa Gershbein", "mba", back=("mba.html", "Back to At McCombs"), body="""
<article class="blog">
  <header class="page-title">
    <h1>Is the AI boom built on <span class="hl">borrowed time?</span></h1>
    <p class="meta">TomorrowX Summit · Nov 17 – 18, 2026</p>
  </header>

  <figure class="trek-hero"><img src="images/tomorrowx-crowd.jpg" alt="The TomorrowX stage and screens at the Moody Center, seen over rows of attendees with their laptops open" width="1600" height="1200"></figure>

  <div class="post">
    <p class="hook">TomorrowX was two days of tech CEOs and investors, and I was there as a first-year MBA in marketing. The arguments I found most interesting were about who carries the risk.</p>
    <p>In November I went to <a href="https://tomorrowxsummit.com/" target="_blank" rel="noopener">TomorrowX Summit</a> at the Moody Center on the UT Austin campus, on a student pass. It's invite-only, and its own website pitches it as "two days with the CEOs in your portfolio." The theme was how AI can revive the American dream. Most sessions were short main-stage conversations, usually an investor interviewing a CEO. Over two days I heard from the people building and financing AI's chips, data centers, power plants, and the deals behind them. The best moments were when they disagreed, especially about money! Figures below are as speakers said them on stage. A few notes at the end flag where public sources tell a different story.</p>

    <h2>Everyone on stage had a stake</h2>
    <p><img class="wrap-img right" src="images/tomorrowx-stage.jpg" alt="The TomorrowX stage and its giant screen, seen from the upper seats of the Moody Center" width="750" height="1000" loading="lazy">Almost everyone on stage had money riding on what they were talking about, and the format made that hard to miss. Interviewers often came from firms that back the company on stage, like a16z with Coinbase and Valor with Zipline, and the top pass, at $10,000, came with private meetings with the companies. Some speakers just said it out loud! Blackstone's president argued that market negativity has gone too far, then noted that a shakeout would mean less competition for Blackstone. One credit investor said their fund is positioned against the riskier borrowers. Dell's founder, with an earnings report days away, said the build-out only goes wrong if AI simply doesn't work.</p>
    <p>On day two, the hosts talked about making a YouTube ad to flip the narrative on data centers, which one of them called a terrible name. As a marketer, I found that last one fascinating! A lot of this summit was about managing how people feel about AI.</p>

    <h2>Boom vs. bubble</h2>
    <p>Blackstone's president made the strongest case against a bubble, using three tests. On valuation, the Nasdaq traded at more than 60 times earnings in the dot-com era, compared with about 17 times next year's earnings today, by the speaker's estimate<sup class="fn"><a href="#fn-1" id="fnref-1" aria-label="Note 1">1</a></sup>. On speculation, telecom companies in the 1990s laid fiber and hoped demand would come, while today demand is ahead of supply. On leverage, homebuyers in 2006 borrowed 90% or more. This build-out is mostly paid for by the biggest tech companies, which are expected to generate about $1 trillion of EBITDA (a rough measure of operating cash flow) next year<sup class="fn"><a href="#fn-2" id="fnref-2" aria-label="Note 2">2</a></sup>.</p>
    <p>Almost every speaker also reached for a history lesson. Arm's CEO compared AI to the transcontinental railroads, overbuilt in the 1870s until European investors pulled their money and the stock market crashed. The railroads still changed everything. A credit investor who had lived through the telecom and shale booms said it's crazy to think AI won't have periods of oversupply too. Intel's CEO called some correction healthy. My takeaway is that AI could change the world, like the railroads did, and still wipe out the people who paid for it too early.</p>
    <p>That same credit investor said 99 out of 100 people they'd talked to that week expected the chip shortage to last another year, which felt skewed too far one way. In their view, the stock and bond markets were already pricing in a bigger risk of too much capacity. Several sessions opened by asking executives about their falling stock prices. Not the easiest opening question!</p>

    <h2>Contracts first vs. returns first</h2>
    <p>The biggest disagreement I heard was about how to pay for all of this. Blackstone puts most of its money in only once a tenant, typically a company worth trillions, signs a 15- to 20-year lease. CoreWeave said it only buys chips after a customer signs a take-or-pay contract, meaning the customer pays whether or not it uses the capacity, and it asks customers to prepay 20 to 25%. Micron said its 26 multi-year supply agreements came with $32 billion of upfront cash and commitments.</p>
    <p>The CEO of Base Power, a battery and power startup, called that approach backwards. Build something that earns strong returns first, around 30% before any borrowing, and lenders will line up to finance it. Contracts also don't make risk disappear. The interviewer at the Micron session, a 27-year semiconductor veteran, said every take-or-pay deal they'd seen in that time was either broken or became an albatross. Then they called "this time is different" a very dangerous thing for an investor to say, and said it anyway. If the end customers never show up, whoever signed the contract takes the loss.</p>
    <p>I spent years in client success at two startups, and my job was getting customers to renew. A take-or-pay deal guarantees payments while the contract lasts. So how many of these customers sign again when it ends?</p>

    <h2>Lenders vs. accountants</h2>
    <p>Companies spread the cost of a chip over its useful life, which is called depreciation. CoreWeave said the industry uses about six years<sup class="fn"><a href="#fn-3" id="fnref-3" aria-label="Note 3">3</a></sup> and argued chips last even longer. Its older A100 chips are now contracted through 2029, roughly eight years of use by CoreWeave's own estimate, at higher prices than their original contracts.</p>
    <p>The lenders on the credit panel described something different. They said loans against chips are being paid back in two to three years<sup class="fn"><a href="#fn-4" id="fnref-4" aria-label="Note 4">4</a></sup>, and that a gigawatt of next year's chips may produce 10 times the output of a gigawatt of older ones. If new chips are that much better, how long will the old ones really earn their keep? Depreciation sounds boring, I know! But stretching a chip's useful life makes today's profits look bigger. An investor on the CoreWeave panel said its unsecured debt was trading around a 15% yield, well below face value. CoreWeave's answer was that its returns on chips beat that.</p>

    <h2>Who pays?</h2>
    <p><strong>Smaller AI companies.</strong> According to the credit panel, the biggest players are hoarding chips and cheap capital, and everyone else pays more to borrow.</p>
    <figure class="rate-chart" aria-labelledby="rate-chart-title">
      <figcaption id="rate-chart-title"><strong>What it costs to borrow against AI chips</strong><span>Rates quoted by a credit investor at TomorrowX</span></figcaption>
      <ul>
        <li style="--v:8"><span class="who">Loans backed by Nvidia or Broadcom</span><span class="track"><span class="bar" aria-hidden="true"></span><span class="val">7.5–8%</span></span></li>
        <li style="--v:8.5"><span class="who">SpaceX, secured by its chips</span><span class="track"><span class="bar" aria-hidden="true"></span><span class="val">8.5%</span></span></li>
        <li style="--v:12"><span class="who">A strong neocloud, secured by its chips</span><span class="track"><span class="bar" aria-hidden="true"></span><span class="val">about 12%</span></span></li>
        <li style="--v:15"><span class="who">Smaller AI clouds and labs, plus warrants</span><span class="track"><span class="bar" aria-hidden="true"></span><span class="val">15%+</span></span></li>
      </ul>
    </figure>
    <p>One panelist cited an estimate that neoclouds, the newer AI-focused cloud companies, need to earn 30 to 40% more per gigawatt than big tech on the same chips just to cover their cost of capital. Some run what a panelist called a WeWork-like model: borrow long-term, buy chips, and rent them out short-term. That works in a shortage and breaks in a glut. The panel said some of these companies' convertible bonds trade at 50 to 70 cents on the dollar<sup class="fn"><a href="#fn-5" id="fnref-5" aria-label="Note 5">5</a></sup>, and expects a wave of acquisitions.</p>
    <p><strong>Everyday consumers.</strong> Intel's CEO said AI demand has pushed memory prices up almost six or seven times, which is squeezing phones and low-end PCs. Part of the build-out's cost lands on people buying a phone or a cheap laptop.</p>
    <p><strong>Towns.</strong> Meta's president said Meta only builds where it's welcome, and that its utility deal in Richland Parish, Louisiana, will cut residents' power costs by more than $2 billion over the project's life<sup class="fn"><a href="#fn-6" id="fnref-6" aria-label="Note 6">6</a></sup>. Because of a local law that sends tax surpluses to teachers, every teacher in the parish got a $50,000 bonus, on a starting salary of $37,000, according to Meta's president<sup class="fn"><a href="#fn-7" id="fnref-7" aria-label="Note 7">7</a></sup>. Cerebras's CEO went further, calling a school's power bill a rounding error on a multibillion-dollar project and saying the first wave of data center builders tried to be sneaky with towns, which backfired. One host said governors should stop complaining and demand a surcharge from the companies. Meta's president acknowledged that data centers became an issue in the midterms. Every benefit I heard came from the companies themselves. As a <a href="https://www.turnermiint.org/" target="_blank" rel="noopener">MIINT Fellow</a>, I'm learning how impact investors do due diligence, and a company's own numbers are only the first step. I'd want to hear from the people paying the electric bills.</p>
    <p><strong>Workers.</strong> Construction is booming. Blackstone's president expects about 70,000 workers on its data center sites by the end of next year, up from about 10,000 a couple of years ago. Further down the line it's less clear. Zipline's CEO said delivery drivers are paid less every year, possibly below minimum wage, and that one of Zipline's fleet commanders oversees 100 aircraft, which Zipline frames as fewer, better-paid jobs. An interviewer described anxiety among young people trained for entry-level office jobs, and the answers were mostly encouragement. I didn't hear anyone say how many construction jobs last once a building is finished. As a student heading into internship recruiting, I want to know which entry-level roles companies still plan to hire for.</p>
    <p><strong>Banks.</strong> Morgan Stanley's head of wealth management argued that AI agents will soon move people's idle cash for them, and that will hit banks where they make money.</p>
    <div class="quiz" data-answer="2">
      <p class="quiz-q">Quick guess. How much does the average US household give up each year by leaving cash in low-interest bank accounts, by Morgan Stanley's math?</p>
      <div class="quiz-opts"><button type="button" data-pick="1">$300</button><button type="button" data-pick="2">$3,000</button><button type="button" data-pick="3">$30,000</button></div>
      <p class="quiz-result"><strong class="quiz-verdict"></strong> About $3,000! US deposits total about $21 trillion and earn about 1.8% on average, while the risk-free rate is about 4%.</p>
    </div>
    <script src="quiz.js" defer></script>
    <p>Banks make a lot of money on the gap between what deposits earn (about 1.8%) and what safe Treasury bills pay (about 4%). That gap mostly exists because moving money is a hassle. Squeeze it toward zero and bank profits shrink, which, the speaker said, is why financial stocks have sold off every time a new AI finance tool is announced. Coinbase's CEO described the same money moving into stablecoins: Coinbase earns about half of the interest income on USDC, and stablecoin payments surge on weekends when banks are closed. Morgan Stanley's case was that this ends in fewer, bigger winners rather than a collapse. When stock quotes moved from fractions to pennies in 2001, spreads collapsed and something like 90% of market makers went out of business, by the speaker's count<sup class="fn"><a href="#fn-8" id="fnref-8" aria-label="Note 8">8</a></sup>, but the firms that adapted thrived.</p>

    <h2>Will cheaper AI shrink the bill?</h2>
    <p>The whole build-out assumes demand keeps climbing, and a few talks complicated that. DoorDash's cofounder said its AI spending rose 20 times this year, then leveled off once it switched to cheaper open models it fine-tunes itself. The interviewer said companies doing that get frontier-level results at 30 to 40% of the cost, though spending tends to climb again. Coinbase's CEO said a small model trained on Coinbase's own data beat the top models on a narrow task.</p>
    <p>On the other side, AlphaSense's CEO argued that high-stakes work like finance needs the most powerful models, and that the open-model story is pushed by startups with negative margins. AlphaSense's token use is up 10 times this year. If good-enough AI gets cheap fast, the companies that borrowed to build capacity for expensive AI could be the ones left holding it.</p>

    <h2>What I'm watching, and what I'd ask</h2>
    <p>I left with a list of numbers to watch: how long chips are really depreciated, how much AI capacity turns into paying customers, what the riskiest borrowers pay, and what families near new data centers pay for power. I also left with questions I'd love to ask:</p>
    <ul class="asks">
      <li><strong>CoreWeave:</strong> what happens to the eight-year math if next year's chips really produce 10 times more?</li>
      <li><strong>Blackstone:</strong> if a shakeout helps you, how do you decide when to wait?</li>
      <li><strong>Meta:</strong> what are Richland Parish residents actually paying for power today?</li>
      <li><strong>Micron:</strong> what would make a customer walk away from a five-year supply deal?</li>
      <li><strong>The credit panel:</strong> what's the first sign a shortage is turning into a glut?</li>
    </ul>
    <p>Thank you to the TomorrowX team for saving seats for students, and for putting people on stage who didn't all agree!</p>

    <section class="footnotes" aria-labelledby="fn-h">
      <h2 id="fn-h">Fact-checks</h2>
      <p>Where public sources differ from what was said on stage, or add context. Checked in November 2026.</p>
      <ol>
        <li id="fn-1">Public data puts it a bit higher: the Nasdaq-100 traded at about 21 times forward earnings at the end of October 2026. <a href="https://siblisresearch.com/data/nasdaq-100-pe-ratio/" target="_blank" rel="noopener">Siblis Research</a>. <a class="fn-back" href="#fnref-1" aria-label="Back to note 1 in the text">↩</a></li>
        <li id="fn-2">I couldn't find a published EBITDA estimate. Reuters, using LSEG estimates, projects the five biggest spenders' operating cash flow rising about $340 billion from 2025 to 2027, while their capex rises about $534 billion. <a href="https://www.thestar.com.my/tech/tech-news/2026/07/22/analysis-ai-investment-boom-puts-big-tech039s-free-cash-flow-under-pressure" target="_blank" rel="noopener">Reuters via The Star, Jul 22, 2026</a>. <a class="fn-back" href="#fnref-2" aria-label="Back to note 2 in the text">↩</a></li>
        <li id="fn-3">Confirmed: the biggest tech companies depreciate GPUs over roughly five to six years. Fortune argues the hardware's real economic life is closer to three. <a href="https://fortune.com/2026/04/15/data-centers-hyperscalers-spending-billions-on-hardware-thats-worthless-in-3-years/" target="_blank" rel="noopener">Fortune, Apr 15, 2026</a>. <a class="fn-back" href="#fnref-3" aria-label="Back to note 3 in the text">↩</a></li>
        <li id="fn-4">Public deals I found run longer than that and pay down steadily along the way. Lambda's $926 million loan matures at the end of 2030 on a schedule matched to the chips' useful life, its $1 billion loan in 2033, and CoreWeave's $8.5 billion facility in 2032. <a href="https://www.storagenewsletter.com/2026/09/22/lambda-closes-926-million-senior-secured-term-loan-b-facility-backing-gpu-deployment-for-an-investment-grade-customer/" target="_blank" rel="noopener">StorageNewsletter</a>; <a href="https://lambda.com/blog/lambda-closes-1-billion-senior-secured-fixed-rate-financing" target="_blank" rel="noopener">Lambda, Oct 1, 2026</a>; <a href="https://www.barchart.com/story/news/1061388/coreweave-closes-landmark-8-5-billion-financing-facility-achieving-first-investment-grade-rated-gpu-backed-financing" target="_blank" rel="noopener">Barchart</a>. <a class="fn-back" href="#fnref-4" aria-label="Back to note 4 in the text">↩</a></li>
        <li id="fn-5">Public reports support the top of that range: Nebius's convertible bonds fell to about 70 cents. I couldn't find any reported near 50. <a href="https://finimize.com/content/nvidias-ai-backstops-suddenly-look-less-certain" target="_blank" rel="noopener">Finimize</a>. <a class="fn-back" href="#fnref-5" aria-label="Back to note 5 in the text">↩</a></li>
        <li id="fn-6">Entergy says the Meta agreement saves customers about $2 billion over 20 years, on top of $650 million announced earlier. These are the companies' own projections. <a href="https://www.entergy.com/news/entergy-louisiana-announces-a-new-agreement-with-meta-that-will-deliver-an-additional-2b-in-customer-savings" target="_blank" rel="noopener">Entergy, Mar 27, 2026</a>. <a class="fn-back" href="#fnref-6" aria-label="Back to note 6 in the text">↩</a></li>
        <li id="fn-7">Close, but not every teacher gets the same amount. The bonuses come from a 1% local sales tax under a 1968 ordinance, which surged with Meta's construction, and run up to about $50,900 depending on role and years of service. Starting pay for a new teacher with a bachelor's degree is $36,371. <a href="https://www.entrepreneur.com/business-news/hundreds-of-louisiana-teachers-are-getting-50000-bonuses-this-year-heres-why" target="_blank" rel="noopener">Entrepreneur, Jun 15, 2026</a>; <a href="https://richland.k12.la.us/wp-content/uploads/2024/07/teacher-salary-schedule-20240709.pdf" target="_blank" rel="noopener">Richland Parish salary schedule</a>. <a class="fn-back" href="#fnref-7" aria-label="Back to note 7 in the text">↩</a></li>
        <li id="fn-8">Directionally right, but 90% is high. The GAO found NYSE specialist firms fell from 25 to 7 between 1999 and 2004, and Nasdaq market makers from almost 500 to about 260, with other causes like electronic trading also at play. <a href="https://www.govinfo.gov/content/pkg/GAOREPORTS-GAO-05-535/html/GAOREPORTS-GAO-05-535.htm" target="_blank" rel="noopener">GAO, May 2005</a>. <a class="fn-back" href="#fnref-8" aria-label="Back to note 8 in the text">↩</a></li>
      </ol>
    </section>
  </div>
</article>
""")

# ---------- FORTE BLOG ----------
page("forte.html", "Forté Leadership Conference · Vanessa Gershbein", "mba", back=("mba.html", "Back to At McCombs"), body="""
<article class="blog">
  <header class="page-title">
    <h1>My MBA started <span class="hl">before day one</span></h1>
    <p class="meta">Forté · June 26 – 27, 2026</p>
  </header>

  <figure class="trek-hero"><img src="images/forte-cohort.jpg" alt="The McCombs group in matching burnt-orange shirts in front of the Forté #MoreWomenLeading backdrop" width="1400" height="1050"></figure>

  <div class="post">
    <p class="hook">Before my first MBA class, I spent two days in a ballroom in Atlanta with 600+ other incoming MBA students.</p>
    <p>As a Forté Fellow, I attended the Forté MBA Leadership Conference in June, a two-day event for incoming MBA students at Forté member schools. Day one was about exploring careers. Day two was a professional development day focused on the skills that carry you through recruiting and beyond.</p>

    <h2>Meeting my class early</h2>
    <p><img class="wrap-img right" src="images/forte-sign.jpg" alt="The McCombs group throwing up Hook 'em Horns behind a glowing FORTÉ sign" width="1179" height="848">The McCombs group showed up in matching burnt-orange shirts, and it was the first time many of us were in the same room! By the time we got to Austin for orientation, I already had familiar faces, and a group of women I knew I could lean on through recruiting.</p>

    <h2>Day one: seeing what's possible</h2>
    <p>Friday was about exploring careers, and I used it to test my assumptions about where an MBA could take me. I went to three panels.</p>
    <p><strong>Marketing and Brand Management</strong> was the obvious pick for me. The panel had marketing leaders from Amazon, TD Bank, and American Airlines, moderated by a marketer from Boston Scientific. Seeing brand managers from e-commerce, banking, airlines, and medical devices on one stage showed me how well those skills carry across industries.</p>
    <p><strong>Technology</strong> had panelists from PwC, Dell Technologies, and ZS, moderated by someone from Meta. Two of the four came from consulting firms, which was a useful reminder that you can build a tech career from the outside in.</p>
    <p><strong>Beyond the Familiar: Exploring Differentiated MBA Career Paths</strong> was the one I picked to stretch myself. The panelists worked in strategy at Teach For America, commercial real estate at Trammell Crow, and franchise strategy at Sony Interactive Entertainment. I wouldn't have pictured any of those as MBA paths before that session.</p>

    <h2>Day two: building the skills</h2>
    <p><img class="wrap-img left" src="images/forte-tables.jpg" alt="Conference tables in a ballroom under the Forté More women leading sign" width="1050" height="1400">Saturday started with a plenary on recruiting in the age of AI: how it's changing the way companies hire and candidates get hired, how to stand out in an AI-assisted search, and which skills matter most as it evolves. None of us had started recruiting yet, so the timing was good. The rest of the day was hands-on, with workshops on negotiation, the nuance of networking, executive presence, and preparing for MBA interviews.</p>
    <p>The highlight for me was the alumni table talks, where Forté MBA alumnae led small-group conversations. Our table was led by a Darden MBA alumna whose career has moved from Capital One to PwC's New Ventures incubator to product leadership at Amazon, and back to Capital One in enterprise data. She answered every question honestly and made mentorship feel like something to start now.</p>

    <figure class="forte-wide"><img src="images/forte-booth.jpg" alt="Smiling McCombs classmates in a photo booth holding a #MoreWomenLeading sign" width="1179" height="774"></figure>

    <h2>What I carried into McCombs</h2>
    <p>I left Atlanta with new friends and a clearer map of MBA career paths. I also added two books to my reading list: <i>Runnin' Down a Dream</i> by Bill Gurley and <i>Good to Great</i> by Jim Collins.</p>
  </div>
</article>
""")


# ---------- search engines: robots.txt and sitemap.xml ----------
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{public_url(f)}</loc></url>\n" for f in DESCRIPTIONS)
    + f"  <url><loc>{SITE}/learn/</loc></url>\n"  # the Learning Hub, copied into site/learn/
    + "</urlset>\n", encoding="utf-8")
