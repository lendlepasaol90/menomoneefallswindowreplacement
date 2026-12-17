"""Static site generator. Run: python3 src/build.py  (writes HTML into the repository root)"""
import os, sys, re, json, datetime
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "content"))
import lib
from lib import *
import pages
import services_1, services_2, services_3, services_4

SV = services_1.SERVICES + services_2.SERVICES + services_3.SERVICES + services_4.SERVICES
BY = {s["slug"]: s for s in SV}
NAV_SERVICES = [(BY[k]["name"].replace(" & Foggy Windows", ""), "/%s/" % k) for k in
                ["replacement-windows", "vinyl-replacement-windows", "double-pane-windows", "triple-pane-windows", "custom-window-replacement", "window-glass-replacement"]]
NAV_STYLES = [("All Window Styles", "/window-styles/")] + [(BY[k]["name"], "/%s/" % k) for k in
              ["double-hung-windows", "casement-windows", "sliding-windows", "picture-windows", "bay-and-bow-windows", "awning-windows", "garden-windows", "basement-windows"]]
OUT = []; COUNTS = {}


def emit(path, title, desc, body, **kw):
    out = render(path, title, desc, body, NAV_SERVICES, NAV_STYLES, **kw)
    fp = os.path.join(ROOT, "404.html") if path == "/404.html" else os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(out)
    COUNTS[path] = words(out.split('<main id="main">')[1].split("</main>")[0])
    if path != "/404.html":
        OUT.append(path)


def service_page(s):
    nm = s["name"].replace(" & Foggy Windows", "")
    trail = ([("Window Styles", "/window-styles/")] if s["group"] == "style" else []) + [(s["name"], "/%s/" % s["slug"])]
    cap = "Product example" if s["slug"] in ("double-pane-windows", "triple-pane-windows", "vinyl-replacement-windows") else ("Illustrative example" if s["slug"] == "window-glass-replacement" else "Window inspiration")
    b = page_head(trail, s["kicker"], s["h1"], s["lede"], s["hero"], cap=cap)
    toc, secs = [], []
    for i, (h, text, im) in enumerate(s["sections"]):
        sid = slugify(h)
        toc.append('<li><a href="#%s">%s</a></li>' % (sid, h))
        fig = '<figure class="%s" data-r>%s<figcaption>%s</figcaption></figure>' % ("is-tall" if i % 3 == 2 else "", img(im, sizes="(max-width: 980px) 100vw, 720px"), e(IMAGES[im][1])) if im else ""
        secs.append('<section id="%s" data-r><h2>%s</h2>%s%s</section>' % (sid, h, md(text), fig))
    toc.append('<li><a href="#faq">Questions</a></li>')
    b += ('<div class="wrap article"><aside class="toc" aria-label="On this page"><p>On this page</p><ol>%s</ol>%s</aside><div class="prose">%s</div></div>'
          % ("".join(toc), btn("Free Estimate", estimate=True, small=True), "".join(secs)))
    b += '<section class="sec sec--linen" id="faq"><div class="wrap lead-col"><div data-r><p class="kicker">FAQ</p><h2>%s: common questions</h2></div><div data-r>%s</div></div></section>' % (nm, faq_block(s["faqs"]))
    rel = "".join('<a href="/%s/">%s<b>%s</b><span>%s</span></a>' % (k, ph(BY[k]["hero"], "", sizes="(max-width: 820px) 100vw, 33vw", reveal=False), BY[k]["name"], BY[k]["short"]) for k in s["related"])
    b += '<section class="sec"><div class="wrap"><div class="head" data-r><p class="kicker">Keep exploring</p><h2>Related window services</h2></div><div class="rel" data-r>%s</div></div></section>' % rel
    b += cta_block("Request a free estimate for %s" % nm.lower(), "We will inspect and measure your openings in Menomonee Falls and give you a written, itemized estimate.")
    schema = [{"@type": "Service", "name": nm, "serviceType": nm, "description": s["desc"], "url": SITE["domain"] + "/%s/" % s["slug"],
               "provider": {"@id": SITE["domain"] + "/#business"}, "areaServed": {"@type": "City", "name": "Menomonee Falls, Wisconsin"}}, faq_schema(s["faqs"])]
    emit("/%s/" % s["slug"], s["title"], s["desc"], b, og_image=s["hero"], schema=schema, trail=trail, preload=(s["hero"], "100vw"))


for s in SV:
    service_page(s)
hb, hs = pages.home(SV)
emit("/", "Window Replacement Menomonee Falls, WI | Replacement Windows",
     "Replacement windows for Menomonee Falls, WI homes. Double-hung, casement, sliding, picture and bay windows, vinyl frames and energy-efficient glass. Free estimates.",
     hb, schema=hs, preload=("window-replacement-hero", "100vw"))
emit("/about/", "About Us | Menomonee Falls Window Replacement", "How Menomonee Falls Window Replacement approaches residential window projects: careful workmanship, honest product advice and clear communication.", pages.about(), trail=[("About", "/about/")], og_image="dark-frames-garden-room", preload=("dark-frames-garden-room", "100vw"))
emit("/our-process/", "Our Window Replacement Process | Menomonee Falls, WI", "Consultation, measurement, product selection, written estimate, installation and walkthrough: the six steps of a window replacement in Menomonee Falls.", pages.process(), trail=[("Our Process", "/our-process/")], og_image="installer-measuring-glass", preload=("installer-measuring-glass", "100vw"))
emit("/service-areas/", "Service Area | Window Replacement in Menomonee Falls, WI", "We replace windows for homeowners throughout the Village of Menomonee Falls, WI (53051). See our coverage and how local homes and weather shape our advice.", pages.areas(), trail=[("Service Areas", "/service-areas/")], og_image="suburban-two-story", preload=("suburban-two-story", "100vw"))
emit("/contact/", "Contact | Free Window Estimate in Menomonee Falls, WI", "Request a free window replacement estimate in Menomonee Falls, WI. Send your project details or call to arrange an in-home measurement.", pages.contact(), trail=[("Contact", "/contact/")])
pb, ps = pages.problems()
emit("/window-problems/", "Window Problems: Repair or Replace? | Menomonee Falls, WI", "Rotted sills, drafts, broken hardware and leaks explained. A homeowner guide to common window problems and when replacement makes sense.", pb, schema=ps, trail=[("Window Problems", "/window-problems/")], og_image="peeling-paint-wood", preload=("peeling-paint-wood", "100vw"))
emit("/window-styles/", "Window Styles Guide | Replacement Windows Menomonee Falls", "Compare replacement window styles for your Menomonee Falls home: double-hung, casement, sliding, picture, bay and bow, awning, garden and basement windows.", pages.styles_hub(SV), trail=[("Window Styles", "/window-styles/")], og_image="beamed-room-black-grilles", preload=("beamed-room-black-grilles", "100vw"))
emit("/gallery/", "Window Gallery: Styles and Ideas | Menomonee Falls, WI", "Browse window styles and ideas: double-hung, casement, sliding, picture, bay and bow, vinyl, energy-efficient and modern residential windows.", pages.gallery(), trail=[("Gallery", "/gallery/")])
emit("/privacy-policy/", "Privacy Policy | Menomonee Falls Window Replacement", "How contact details sent through the Menomonee Falls Window Replacement estimate forms are used, shared and protected, and how to ask for changes.", pages.privacy(), trail=[("Privacy Policy", "/privacy-policy/")])
emit("/404.html", "Page Not Found | Menomonee Falls Window Replacement", "The page you were looking for could not be found.", pages.notfound(), robots="noindex, follow")

today = datetime.date.today().isoformat()
pri = lambda p: "1.0" if p == "/" else ("0.9" if p.strip("/") in BY else ("0.3" if "privacy" in p else "0.7"))
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    "  <url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n" % (SITE["domain"], p, today, pri(p)) for p in sorted(OUT, key=lambda p: (p != "/", p))) + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write("User-agent: *\nAllow: /\nDisallow: /src/\nDisallow: /docs/\n\nSitemap: %s/sitemap.xml\n" % SITE["domain"])
open(os.path.join(ROOT, "_headers"), "w").write("/assets/img/*\n  Cache-Control: public, max-age=31536000, immutable\n\n/assets/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n\n/assets/css/*\n  Cache-Control: public, max-age=604800\n\n/assets/js/*\n  Cache-Control: public, max-age=604800\n\n/src/*\n  X-Robots-Tag: noindex\n\n/docs/*\n  X-Robots-Tag: noindex\n\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n")
open(os.path.join(ROOT, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="9" fill="#1D3B3A"/><path d="M9 33V18a11 11 0 0 1 22 0v15Z" fill="none" stroke="#fff" stroke-width="2.4"/><path d="M20 7v26M9 21h22" stroke="#fff" stroke-width="2.4"/><path d="M12 18.5a8 8 0 0 1 6.5-7.8v7.8Z" fill="#B26B3A"/></svg>')
cfg = os.path.join(ROOT, "assets/js/config.js")
if not os.path.exists(cfg):
    open(cfg, "w").write('/* Site settings.\n   formEndpoint: a URL that accepts a JSON POST of estimate requests (Formspree, Basin, a Cloudflare Pages Function, etc.).\n   Leave empty until a tested endpoint exists: the forms then tell visitors to call instead of pretending to send. */\nwindow.MFWR_CONFIG = {\n  formEndpoint: "",\n  phone: "%s"\n};\n' % SITE["phone"])
json.dump(COUNTS, open(os.path.join(ROOT, "docs/word-counts.json"), "w"), indent=1)
for p, c in COUNTS.items():
    print("%5d  %s" % (c, p))
print("images used:", len(lib._used), "unused:", [k for k in IMAGES if k not in lib._used])
