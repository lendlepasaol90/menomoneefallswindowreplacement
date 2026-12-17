"""Shared helpers and page chrome for the Menomonee Falls static site generator."""
import html, json, re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from images import IMAGES
from icons import STYLE_ICONS, POINT_ICONS, glass_svg

SITE = {
    "name": "Menomonee Falls Window Replacement",
    "domain": "https://menomoneefallswindowreplacement.com",
    # ---- PLACEHOLDERS: replace with verified business details before launch ----
    "phone": "(262) 555-0142", "tel": "+12625550142",
    "email": "hello@menomoneefallswindowreplacement.com",
    "hours": "Hours to be announced",
}
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
e = html.escape

ARROW = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 10h13M11 5l5 5-5 5"/></svg>'
CHEV = '<svg viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M1.5 3.5 5 7l3.5-3.5"/></svg>'
PHONE = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 3h3l1.5 4-2 1.5a10 10 0 0 0 5 5l1.5-2 4 1.5v3a1.5 1.5 0 0 1-1.6 1.5C8.6 17 3 11.4 2.5 4.6A1.5 1.5 0 0 1 4 3Z"/></svg>'
MARK = ('<svg viewBox="0 0 38 44" fill="none" aria-hidden="true"><path d="M2 42V19a17 17 0 0 1 34 0v23Z" stroke="currentColor" stroke-width="2.4"/>'
        '<path d="M19 2.5V42M2 24h34" stroke="currentColor" stroke-width="2.4"/><path d="M6.5 19.5a12.5 12.5 0 0 1 10-12.2v12.2Z" fill="#B26B3A"/></svg>')
FACT_ICONS = {
    "tape": POINT_ICONS["measure"], "doc": POINT_ICONS["doc"], "talk": POINT_ICONS["talk"], "pin": POINT_ICONS["pin"],
}


def md(text):
    """Blocks separated by blank lines; '- ' lists; '### ' h3; raw html; [a](b); **b**."""
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        block = block.strip()
        if not block:
            continue
        if block.startswith("<"):
            out.append(block); continue
        block = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', block)
        block = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", block)
        if block.startswith("### "):
            out.append("<h3>%s</h3>" % block[4:])
        elif block.startswith("- "):
            items = [l[2:].strip() for l in block.split("\n") if l.strip().startswith("- ")]
            out.append("<ul>" + "".join("<li>%s</li>" % i for i in items) + "</ul>")
        else:
            out.append("<p>%s</p>" % " ".join(l.strip() for l in block.split("\n")))
    return "\n".join(out)


def words(t):
    t = re.sub(r"<(script|style|svg)[\s\S]*?</\1>", " ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.-]*", html.unescape(t)))


def slugify(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


_used = {}
_size = {}
def src(key):
    return "/assets/img/menomonee-falls-%s" % key


def img(key, sizes="(max-width: 900px) 100vw, 50vw", eager=False, cls=""):
    n, alt = IMAGES[key]
    _used[key] = _used.get(key, 0) + 1
    if key not in _size:
        from PIL import Image
        _size[key] = Image.open(os.path.join(ROOT, "assets/img/menomonee-falls-%s.webp" % key)).size
    w, h = _size[key]
    b = src(key)
    return ('<img src="%s.webp" srcset="%s-800.webp 800w, %s.webp %dw" sizes="%s" width="%d" height="%d" alt="%s"%s%s>'
            % (b, b, b, w, sizes, w, h, e(alt), ' class="%s"' % cls if cls else "",
               ' fetchpriority="high" decoding="async"' if eager else ' loading="lazy" decoding="async"'))


def ph(key, shape="ph--soft", sizes="(max-width: 900px) 100vw, 50vw", cap=None, reveal=True):
    fig = '<figure class="ph %s"%s>%s</figure>' % (shape, " data-r" if reveal else "", img(key, sizes))
    return '<div>%s<p class="ph-cap">%s</p></div>' % (fig, cap) if cap else fig


def btn(label, href=None, kind="copper", estimate=False, small=False, arrow=True):
    cls = "btn btn--%s%s" % (kind, " btn--sm" if small else "")
    a = ARROW if arrow else ""
    if estimate:
        return '<button type="button" class="%s" data-estimate>%s%s</button>' % (cls, label, a)
    return '<a class="%s" href="%s">%s%s</a>' % (cls, href, label, a)


def more(label, href):
    return '<a class="more" href="%s">%s %s</a>' % (href, label, ARROW)


def tel(cls=""):
    return '<a href="tel:%s"%s>%s</a>' % (SITE["tel"], ' class="%s"' % cls if cls else "", SITE["phone"])


WINDOW_TYPES = ["Double-Hung", "Casement", "Sliding", "Picture", "Bay", "Bow", "Awning", "Garden", "Basement", "Custom Windows", "Not Sure"]
PROJECT_TYPES = ["Replace One Window", "Replace Multiple Windows", "Whole-Home Window Replacement", "Energy-Efficient Window Upgrade",
                 "Broken or Foggy Window", "Window Glass Replacement", "Window Frame Problems", "Other"]


def _opts(xs):
    return '<option value="">Choose one</option>' + "".join("<option>%s</option>" % x for x in xs)


def lead_form(pid, submit="Send My Estimate Request"):
    return f'''<form data-lead novalidate aria-label="Window replacement estimate request">
<div class="grid2">
 <div class="f"><label for="{pid}-name">Name</label><input id="{pid}-name" name="name" type="text" autocomplete="name" required><span class="e">Please add your name.</span></div>
 <div class="f"><label for="{pid}-phone">Phone Number</label><input id="{pid}-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required><span class="e">Please enter a 10-digit phone number.</span></div>
 <div class="f"><label for="{pid}-email">Email</label><input id="{pid}-email" name="email" type="email" autocomplete="email" required><span class="e">Please enter a valid email.</span></div>
 <div class="f"><label for="{pid}-zip">ZIP Code</label><input id="{pid}-zip" name="zip" type="text" inputmode="numeric" autocomplete="postal-code" required><span class="e">Please enter a 5-digit ZIP code.</span></div>
 <div class="f"><label for="{pid}-windows">Number of Windows</label><input id="{pid}-windows" name="windows" type="number" min="1" max="200" inputmode="numeric"><span class="e">Use a number between 1 and 200.</span></div>
 <div class="f"><label for="{pid}-type">Window Type</label><select id="{pid}-type" name="window_type">{_opts(WINDOW_TYPES)}</select></div>
</div>
<div class="f"><label for="{pid}-project">Project Type</label><select id="{pid}-project" name="project_type" required>{_opts(PROJECT_TYPES)}</select><span class="e">Please choose a project type.</span></div>
<div class="f"><label for="{pid}-desc">Project Description</label><textarea id="{pid}-desc" name="description" placeholder="Which rooms, roughly how old the windows are, and what is bothering you about them."></textarea></div>
<div class="f"><fieldset><legend>Preferred Contact Method</legend><div class="chips">
 <label><input type="radio" name="contact_method" value="Phone" checked> Phone call</label>
 <label><input type="radio" name="contact_method" value="Email"> Email</label>
 <label><input type="radio" name="contact_method" value="Text"> Text message</label></div></fieldset></div>
<div class="trap" aria-hidden="true"><label for="{pid}-company">Company</label><input class="trap-field" id="{pid}-company" name="company" type="text" tabindex="-1" autocomplete="off"></div>
<button type="submit" class="btn btn--copper" style="width:100%">{submit}{ARROW}</button>
<div class="form-msg" role="status" aria-live="polite" tabindex="-1"></div>
<p class="fine">Sending this form asks us to contact you about an estimate. It does not book an appointment or commit you to anything.</p>
</form>'''


def quick_form():
    return f'''<form class="quick" data-lead data-quick novalidate aria-label="Begin an estimate request">
 <div class="f"><label for="q-name">Your name</label><input id="q-name" name="name" type="text" autocomplete="name" required><span class="e">Please add your name.</span></div>
 <div class="f"><label for="q-phone">Phone</label><input id="q-phone" name="phone" type="tel" autocomplete="tel" required><span class="e">10-digit number, please.</span></div>
 <div class="f"><label for="q-zip">ZIP code</label><input id="q-zip" name="zip" type="text" inputmode="numeric" autocomplete="postal-code" required><span class="e">5-digit ZIP.</span></div>
 <div class="f"><label for="q-type">Window type</label><select id="q-type" name="window_type">{_opts(WINDOW_TYPES)}</select></div>
 <button type="submit" class="btn btn--pine">Next step{ARROW}</button>
 <div class="form-msg" role="status" aria-live="polite" tabindex="-1"></div>
</form>'''


def faq_block(faqs):
    return '<div class="faq">' + "".join('<details><summary>%s</summary><div class="a">%s</div></details>' % (q, md(a)) for q, a in faqs) + "</div>"


def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", md(a))}} for q, a in faqs]}


def cta_block(h="Let's look at your windows together", p=None):
    p = p or "We measure every opening, explain the options that suit your home, and give you a written estimate to consider at your own pace."
    return f'''<section class="cta"><div class="wrap"><div class="cta-box" data-r><div><h2>{h}</h2><p>{p}</p></div>
<div class="btns">{btn("Get a Free Window Estimate", estimate=True)}<a class="btn btn--white" href="tel:{SITE["tel"]}">{PHONE} {SITE["phone"]}</a></div></div></div></section>'''


def map_embed(title="Map of Menomonee Falls, Wisconsin", h=None):
    st = ' style="height:%s"' % h if h else ""
    return ('<div class="map"%s><iframe title="%s" loading="lazy" referrerpolicy="no-referrer-when-downgrade" '
            'src="https://www.google.com/maps?q=Menomonee+Falls,+Wisconsin,+USA&amp;z=12&amp;output=embed" allowfullscreen></iframe></div>' % (st, title))


def crumbs(trail):
    items = ['<li><a href="/">Home</a></li>']
    for name, url in trail[:-1]:
        items.append('<li><a href="%s">%s</a></li>' % (url, name))
    items.append('<li aria-current="page">%s</li>' % trail[-1][0])
    return '<nav aria-label="Breadcrumb"><ol class="crumbs">%s</ol></nav>' % "".join(items)


def page_head(trail, kicker, h1, lede, image=None, cap="Window inspiration", side=None):
    side = side if side is not None else ('<p>Free in-home measurement and a written estimate for homes in Menomonee Falls.</p>'
                                          '<div class="btns">%s<a class="btn btn--line btn--sm" href="tel:%s">%s %s</a></div>' % (
                                              btn("Get a Free Estimate", estimate=True, small=True), SITE["tel"], PHONE, SITE["phone"]))
    banner = '<figure class="pbanner">%s<figcaption>%s</figcaption></figure>' % (img(image, sizes="100vw", eager=True), cap) if image else ""
    return f'''<section class="phead"><div class="wrap">{crumbs(trail)}
<div class="phead-grid"><div><p class="kicker">{kicker}</p><h1>{h1}</h1><p class="lede">{lede}</p></div>
<div class="phead-side">{side}</div></div>{banner}</div></section>'''


# ------------------------------------------------------------------ chrome
def header(nav_services, nav_styles, current):
    def li(label, url):
        cur = ' aria-current="page"' if url == current else ""
        return '<li><a href="%s"%s>%s</a></li>' % (url, cur, label)
    def sub(label, items, grid=False):
        return ('<li class="has-sub"><button type="button" aria-expanded="false">%s %s</button><ul class="sub%s">%s</ul></li>'
                % (label, CHEV, " sub--grid" if grid else "", "".join(li(a, b) for a, b in items)))
    return f'''<a class="skip" href="#main">Skip to main content</a>
<div class="topbar"><div class="wrap"><span class="tb-note">Replacement windows for Menomonee Falls homes</span><span>Questions? Call {tel()}</span></div></div>
<header class="hdr"><div class="wrap">
 <a class="brand" href="/" aria-label="Menomonee Falls Window Replacement, home">{MARK}<span><b>Menomonee Falls</b><small>Window Replacement</small></span></a>
 <nav class="nav" id="nav" aria-label="Main"><ul>
  {li("Home", "/")}{li("About", "/about/")}
  {sub("Replacement Windows", nav_services)}
  {sub("Window Styles", nav_styles, grid=True)}
  {li("Energy-Efficient Windows", "/energy-efficient-windows/")}{li("Window Problems", "/window-problems/")}
  {li("Gallery", "/gallery/")}{li("Our Process", "/our-process/")}{li("Service Areas", "/service-areas/")}{li("Contact", "/contact/")}
  <li class="nav-extra">{btn("Get a Free Estimate", estimate=True)}<p style="margin:14px 0 0">Or call {tel()}</p></li>
 </ul></nav>
 <button type="button" class="btn btn--copper btn--sm hdr-cta" data-estimate>Get a Free Estimate</button>
 <button type="button" class="burger" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span></button>
</div></header>'''


def footer(nav_services, nav_styles):
    ul = lambda items: "<ul>" + "".join('<li><a href="%s">%s</a></li>' % (b, a) for a, b in items) + "</ul>"
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-grid">
 <div><a class="brand" href="/">{MARK}<span><b>Menomonee Falls</b><small>Window Replacement</small></span></a>
  <p>Replacement windows measured, supplied and installed for homeowners in the Village of Menomonee Falls, Wisconsin.</p>
  <p>{tel()}<br><a href="mailto:{SITE["email"]}">{SITE["email"]}</a><br>{SITE["hours"]}</p></div>
 <div><h2>Services</h2>{ul(nav_services + [("Window Problems", "/window-problems/")])}</div>
 <div><h2>Window Styles</h2>{ul(nav_styles[1:])}</div>
 <div><h2>Menomonee Falls, WI</h2>{map_embed()}
  <p style="margin-top:14px">{' · '.join('<a href="%s">%s</a>' % (b, a) for a, b in [("About", "/about/"), ("Our Process", "/our-process/"), ("Gallery", "/gallery/"), ("Service Areas", "/service-areas/"), ("Contact", "/contact/"), ("Privacy", "/privacy-policy/")])}</p></div>
</div>
<div class="ftr-base"><span>© <span data-year>2026</span> Menomonee Falls Window Replacement</span><span>Photos are illustrative window inspiration and product examples, not completed company projects.</span></div>
</div></footer>
<div class="callbar"><a href="tel:{SITE["tel"]}">{PHONE} Call</a><button type="button" data-estimate>Free Estimate{ARROW}</button></div>
<div class="sheet" id="estimate" role="dialog" aria-modal="true" aria-labelledby="est-title" aria-hidden="true">
 <div class="sheet-bg" data-close></div>
 <div class="sheet-panel"><button type="button" class="x" data-close aria-label="Close estimate form">×</button>
  <div class="sheet-in">
   <div><p class="kicker">Free estimate</p><h2 id="est-title">Tell us about your windows</h2>
    <p class="muted">A few details help us arrive prepared. We will contact you the way you prefer to arrange a time to measure.</p>
    <p class="muted">Rather talk now? Call {tel()}.</p></div>
   <div>{lead_form("s")}</div>
  </div>
 </div>
</div>'''


def org_schema():
    return {"@type": "HomeAndConstructionBusiness", "@id": SITE["domain"] + "/#business", "name": SITE["name"], "url": SITE["domain"] + "/",
            "description": "Residential window replacement and installation for homeowners in Menomonee Falls, Wisconsin.",
            "image": SITE["domain"] + "/assets/img/menomonee-falls-window-replacement-hero.webp",
            "areaServed": {"@type": "City", "name": "Menomonee Falls", "containedInPlace": {"@type": "State", "name": "Wisconsin"}},
            "knowsAbout": ["Replacement windows", "Window installation", "Energy-efficient windows", "Vinyl windows", "Insulated glass"]}


def render(path, title, desc, body, nav_services, nav_styles, og_image="window-replacement-hero", schema=None, trail=None, preload=None, robots="index, follow, max-image-preview:large"):
    url = SITE["domain"] + path
    graph = [org_schema(), {"@type": "WebSite", "@id": SITE["domain"] + "/#site", "url": SITE["domain"] + "/", "name": SITE["name"]}]
    if trail:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE["domain"] + "/"}] + [
            {"@type": "ListItem", "position": i + 2, "name": n, "item": SITE["domain"] + u} for i, (n, u) in enumerate(trail)]})
    graph += schema or []
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    og = "%s/assets/img/menomonee-falls-%s.webp" % (SITE["domain"], og_image)
    pre = ('<link rel="preload" as="image" href="%s.webp" imagesrcset="%s-800.webp 800w, %s.webp 1600w" imagesizes="%s">' % (src(preload[0]), src(preload[0]), src(preload[0]), preload[1])) if preload else ""
    return f'''<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#1D3B3A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE["name"]}">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="US-WI">
<meta name="geo.placename" content="Menomonee Falls">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/newsreader-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/manrope-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="stylesheet" href="/assets/css/site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header(nav_services, nav_styles, path)}
<main id="main">
{body}
</main>
{footer(nav_services, nav_styles)}
<script src="/assets/js/config.js"></script>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''
