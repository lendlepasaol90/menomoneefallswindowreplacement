"""Homepage and supporting pages for Menomonee Falls Window Replacement."""
from lib import *

T = SITE["tel"]; P = SITE["phone"]


def table(caption, head, rows):
    h = "".join('<th scope="col">%s</th>' % x for x in head)
    b = "".join('<tr><th scope="row">%s</th>%s</tr>' % (r[0], "".join("<td>%s</td>" % c for c in r[1:])) for r in rows)
    return '<div class="tbl" data-r><table><caption>%s</caption><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (caption, h, b)


FRAMES = table("Frame materials at a glance", ["Material", "Looks", "Upkeep", "Worth knowing"], [
    ["Vinyl", "Smooth, even color. White and neutrals are standard; many lines add dark exteriors and woodgrain interiors.", "Very low. Wash it; never paint it.", "Insulating chambers and welded corners. Moves with temperature, so installation technique matters."],
    ["Fiberglass", "Slim frames with a painted appearance. Can be repainted later.", "Low.", "Very stiff and stable through temperature swings. Usually priced above vinyl."],
    ["Wood", "Warm and traditional. Stain or paint to suit the room.", "Highest. Bare wood needs regular finishing; cladding protects the outside.", "Insulates naturally but is vulnerable to water if the finish is neglected."],
    ["Aluminum", "Very thin, crisp lines for modern designs.", "Low.", "Strong but conducts heat. Without a thermal break it is a poor fit for Wisconsin homes."],
    ["Composite", "Varies by manufacturer, often similar to painted wood.", "Low.", "Blended materials for stability. Characteristics differ widely between products."],
])

COSTS = table("Factors that move a window estimate", ["What changes", "Tends to cost less", "Tends to cost more"], [
    ["How many windows", "One or two units", "A whole house, though each window often costs less in a larger order"],
    ["Size", "Common, moderate dimensions", "Oversized units and large panes of glass"],
    ["Style", "Fixed glass, single sliders and standard double-hungs", "Casements with multi-point locks; bay, bow and garden windows"],
    ["Frame", "Standard vinyl in white or a neutral", "Fiberglass, wood, clad-wood, dark exteriors and woodgrain finishes"],
    ["Glass", "Low-E double-pane", "Triple-pane, laminated, tempered or decorative glass"],
    ["Shape and layout", "Rectangles built to measure", "Arches, angles, mulled groups, matched grille patterns"],
    ["Existing opening", "Sound, square frames suited to an insert", "Rot or water damage that needs full-frame work and repairs"],
    ["Access", "Ground floor, open approach", "Second stories, masonry, heavy units, tight sites"],
    ["Finishing", "Existing trim kept", "New casing, aluminum wrap, sill or flashing work"],
])


def home(SV):
    styles = [
        ("double-hung-windows", "double-hung", "Double-Hung", "double-hung-flower-boxes", "Two vertical sashes that both slide, usually with tilt-in cleaning."),
        ("casement-windows", "casement", "Casement", "casement-bedroom-pasture", "Side-hinged, crank-operated and sealed tight against wind."),
        ("sliding-windows", "sliding", "Sliding", "wide-windows-living-room", "Glides sideways; ideal for wide, low openings."),
        ("picture-windows", "picture", "Picture", "fixed-glass-woodland", "Fixed glass for maximum daylight and an uninterrupted view."),
        ("bay-and-bow-windows", "bay", "Bay and Bow", "bow-window-five-panel", "Projecting multi-window assemblies with a seat or ledge inside."),
        ("awning-windows", "awning", "Awning", "awning-windows-open", "Top-hinged vents that can stay open in light rain."),
        ("garden-windows", "garden", "Garden", "herbs-on-windowsill", "A small glass bay above the sink for herbs and light."),
        ("basement-windows", "basement", "Basement", "basement-window-brick", "Compact, insulated units for foundation openings."),
    ]
    ex_items = ""
    for slug, ic, name, im, d in styles:
        alt = IMAGES[im][1]
        ex_items += ('<li><a href="/%s/" data-img="%s.webp" data-srcset="%s-800.webp 800w, %s.webp 1600w" data-alt="%s" data-title="%s windows" data-desc="%s">'
                     '%s<span><b>%s</b><small>%s</small></span>%s</a></li>') % (
            slug, src(im), src(im), src(im), e(alt), name, e(d), STYLE_ICONS[ic].replace("<svg ", '<svg class="ic" ', 1), name, d, ARROW.replace("<svg", '<svg class="go"'))
    svc = "".join('<li><a href="/%s/"><span class="n">%02d</span><b>%s</b><span>%s</span></a></li>' % (s["slug"], i + 1, s["name"].replace(" & Foggy Windows", " & Foggy Glass"), s["short"]) for i, s in enumerate(SV))
    faqs = [
        ("How can I tell whether my windows need replacing or just a repair?", "Look for a pattern. One stuck lock, one fogged pane or a strip of tired weatherstripping is usually a contained problem. Soft sills, drafts at several windows, sashes that will not stay put and multiple fogged units at once suggest the windows themselves are worn out. An inspection settles it, and our [window problems guide](/window-problems/) explains what we look for."),
        ("What happens at a free estimate visit?", "We listen to what is bothering you, look at and measure each window you are considering, check frames and sills, talk through suitable styles and glass, and follow up with a written, itemized estimate. There is no fee and no obligation."),
        ("Why don't you list prices on the website?", "Because a price without your measurements and choices behind it is a guess, and guesses tend to mislead. The number of windows, their sizes and styles, the frame and glass you choose and the condition of each opening all change the figure. Your written estimate shows the real cost."),
        ("Can windows be replaced in a Wisconsin winter?", "Yes. We replace one opening at a time, so each part of the house is open to the weather only briefly. Spring through fall is more pleasant, but winter work is routine."),
        ("Which style of window is most energy efficient?", "Fixed glass and compression-seal styles like casements and awnings usually have the lowest air leakage. Overall efficiency, though, depends far more on the glass package, the frame and the installation than on style. Compare NFRC ratings for the actual products."),
        ("Do you work outside Menomonee Falls?", "Menomonee Falls is our focus. If you live nearby, send us your address and we will confirm whether we can help. See our [service areas](/service-areas/) page."),
    ]
    body = f'''
<section class="hero">
 <div class="hero-img">{img("window-replacement-hero", sizes="100vw", eager=True)}</div>
 <span class="hero-tag">Window inspiration</span>
 <div class="wrap"><div class="hero-card">
  <p class="kicker">Menomonee Falls, Wisconsin</p>
  <h1>Quality Window Replacement in <em>Menomonee Falls, WI</em></h1>
  <p class="lede">New windows that fit your openings, suit your house and keep winter where it belongs. We help you compare styles, glass and energy-efficient options, then install them with care.</p>
  <div class="btns">{btn("Get a Free Window Estimate", estimate=True)}{btn("Explore Window Options", "#styles", kind="line")}</div>
  <p class="hero-call">Rather talk first? Call <a href="tel:{T}">{P}</a></p>
 </div></div>
</section>
<section class="quickbar" aria-labelledby="qb-h"><div class="wrap"><h2 id="qb-h">Start your free estimate in under a minute</h2>{quick_form()}</div></section>

<div class="facts"><div class="wrap"><ul>
 <li>{POINT_ICONS["measure"]}<span><b>Every opening measured</b>No guesswork, no filler strips.</span></li>
 <li>{POINT_ICONS["doc"]}<span><b>Itemized written estimates</b>See what each choice costs.</span></li>
 <li>{POINT_ICONS["talk"]}<span><b>Plain-language advice</b>Styles and glass explained simply.</span></li>
 <li>{POINT_ICONS["pin"]}<span><b>Menomonee Falls focus</b>Local homes, local weather.</span></li>
</ul></div></div>

<section class="sec"><div class="wrap two">
 <div data-r>
  <p class="kicker">Who we are</p>
  <h2>Windows are the whole job, not a sideline</h2>
  <p class="lede">Menomonee Falls Window Replacement helps homeowners trade drafty, foggy and hard-to-use windows for new ones that fit properly and feel right in the house.</p>
  <p>We do not build decks, finish basements or sell siding. Residential window replacement is our only line of work, and that focus shapes everything from the first visit onward. We want to know which rooms bother you and why, how you use each space, what shape the frames and sills are in and what you are comfortable spending.</p>
  <p>Then we measure every opening individually, set out the options that genuinely make sense and put the numbers on paper. If a simple repair or a new piece of glass would serve you better than a new window, we will tell you that too.</p>
  <p>{more("How we work", "/about/")}</p>
 </div>
 <div class="pair">{ph("colonial-home-shutters", "ph--arch")}{ph("bedroom-tree-view", "ph--arch")}</div>
</div></section>

<section class="sec sec--linen"><div class="wrap">
 <div class="head" data-r><p class="kicker">Services</p><h2>Residential window replacement services</h2>
 <p>Each topic below has its own detailed page. Start with the one closest to what you are planning.</p></div>
 <ul class="svc-list" data-r>{svc}</ul>
</div></section>

<section class="sec"><div class="wrap">
 <div class="head" data-r><p class="kicker">Why replace</p><h2>What changes when old windows go</h2>
 <p>We will not promise a figure off your heating bill. What homeowners consistently tell us they notice is more practical than that.</p></div>
 <div class="gains" data-r>
  <div>{POINT_ICONS["comfort"]}<h3>Warmer rooms in winter</h3><p>Low-E insulated glass keeps the inside surface of the window far warmer, so the chill that used to radiate off the glass fades and the seat by the window is usable again.</p></div>
  <div>{POINT_ICONS["operate"]}<h3>Windows you actually open</h3><p>Sashes that glide, cranks that turn smoothly and locks that close without a shove. Fresh air on a mild evening stops being a wrestling match.</p></div>
  <div>{POINT_ICONS["clean"]}<h3>Fewer chores</h3><p>No more storm windows in October and screens in April. No more scraping and painting sashes. Tilt-in and lift-out designs bring glass cleaning indoors.</p></div>
  <div>{POINT_ICONS["curb"]}<h3>A house that looks cared for</h3><p>Clean frames, clear glass and consistent grille patterns make a real difference from the curb, and matching hardware tidies up every room inside.</p></div>
 </div>
</div></section>

<section class="sec sec--linen" id="styles"><div class="wrap">
 <div class="head" data-r><p class="kicker">Window styles and configurations</p><h2>Eight styles, each with a job it does best</h2>
 <p>Hover or tap through the list to preview each style, then follow the link for a full guide. Or compare them side by side on our <a href="/window-styles/">window styles</a> page.</p></div>
 <div class="explorer" data-explorer>
  <ul class="ex-list" data-r>{ex_items}</ul>
  <div class="ex-view" data-r><figure class="ph">{img("double-hung-flower-boxes")}</figure><h3>Double-Hung windows</h3><p>Two vertical sashes that both slide, usually with tilt-in cleaning.</p><p style="margin-top:14px">{more("Read about double-hung windows", "/double-hung-windows/")}</p></div>
 </div>
</div></section>

<section class="sec"><div class="wrap">
 <div class="head" data-r><p class="kicker">A closer look</p><h2>The five styles we install most</h2></div>
 <div class="two two--top">
  <div data-r>
   <h3><a href="/double-hung-windows/">Double-hung windows</a></h3>
   <p>The traditional choice for colonials, Cape Cods and older homes near downtown. Both sashes move, so you can let warm air out at the top while cool air comes in at the bottom, and most replacement models tilt inward for cleaning. They sit flush with the wall, which keeps porches and walkways clear.</p>
   <h3><a href="/casement-windows/">Casement windows</a></h3>
   <p>Hinged at the side and opened with a crank, a casement clears the full opening for airflow and closes against a compression gasket that wind only tightens. Easy to reach over sinks and counters, and the single pane of glass gives a clean view.</p>
   <h3><a href="/sliding-windows/">Sliding windows</a></h3>
   <p>The natural fit for the long, low openings on ranches and split-levels. Sashes roll sideways on a track, so there are no springs or cranks to wear out, and nothing swings into the room or the yard.</p>
  </div>
  <div data-r>
   <h3><a href="/picture-windows/">Picture windows</a></h3>
   <p>Fixed glass with no moving parts, which means the slimmest possible frame and the most daylight. Often flanked by casements or double-hungs so the room still gets fresh air. On a large pane, the glass package matters more than anywhere else in the house.</p>
   <h3><a href="/bay-and-bow-windows/">Bay and bow windows</a></h3>
   <p>Assemblies that project from the wall. A bay uses three units at an angle and makes a cozy nook; a bow uses four or more in a gentle curve across a wide wall. Both need proper support, an insulated seat and careful flashing.</p>
   <p class="note">Also available: <a href="/awning-windows/">awning</a>, <a href="/garden-windows/">garden</a> and <a href="/basement-windows/">basement</a> windows, plus <a href="/custom-window-replacement/">custom shapes</a>.</p>
  </div>
 </div>
</div></section>

<section class="sec sec--linen"><div class="wrap two two--flip">
 <div data-r>
  <p class="kicker">The most popular frame</p>
  <h2>Vinyl replacement windows</h2>
  <p>Most windows we install are vinyl, and the reasons are practical. Vinyl will not rot, rust or swell, and it never needs paint. Inside the frame, a series of hollow chambers slows heat on its way out, and fusion-welded corners keep water from finding a seam. It comes in every style on this site, built to the size of your openings.</p>
  <p>Not all vinyl windows are equal, though. Chamber layout, corner welds, internal reinforcement, weatherstripping and sill drainage are what separate a well-made window from a disappointing one. Ask us for a corner sample and we will show you what to look for. Color is no longer limited to white either; many lines offer darker exteriors and woodgrain interiors.</p>
  <p>{more("Vinyl replacement windows", "/vinyl-replacement-windows/")}</p>
 </div>
 {ph("vinyl-profile-section", "ph--soft", cap="Product example: frame cross-section")}
</div></section>

<section class="sec"><div class="wrap two two--wide two--top">
 <div data-r>
  <p class="kicker">Glass packages</p>
  <h2>Double-pane and triple-pane windows</h2>
  <p>Glass makes up most of a window and does most of its insulating. A double-pane unit seals two sheets of glass around a still layer of gas, usually with a Low-E coating on one inner surface. It is today's standard and a world apart from single glass with a storm window.</p>
  <p>Triple-pane adds a third sheet and a second sealed gap. The inside surface stays warmer on a January night, condensation is less likely and some outside noise drops away. The trade-offs are weight and cost, so triple glazing is not automatically the right call for every opening. Many homeowners use it in bedrooms, on big picture windows and on the north and west sides of the house.</p>
  <p>Your estimate can show the rated performance and price of both options for the same window so you can decide where the upgrade is worth it.</p>
  <div class="btns">{more("Double-pane windows", "/double-pane-windows/")}{more("Triple-pane windows", "/triple-pane-windows/")}</div>
 </div>
 <div class="panes" data-r>
  <figure>{glass_svg(2)}<figcaption><b>Double-pane</b>Two lites, one sealed space.</figcaption></figure>
  <figure>{glass_svg(3)}<figcaption><b>Triple-pane</b>Three lites, two sealed spaces.</figcaption></figure>
 </div>
</div></section>

<section class="sec sec--pine"><div class="wrap lead-col">
 <div data-r><p class="kicker">Performance</p><h2>Energy-efficient window options</h2>
 <p>Every efficient window is a combination of features. These are the terms you will see, and the ratings worth comparing.</p>
 <p>{more("Energy-efficient windows", "/energy-efficient-windows/")}</p></div>
 <dl class="gloss" data-r>
  <div><dt>U-factor</dt><dd>How fast heat escapes through the whole window. Lower is better, and in a heating climate it is the first number to compare.</dd></div>
  <div><dt>Solar Heat Gain Coefficient</dt><dd>How much of the sun's heat gets through. Lower helps in summer; a moderate value lets winter sun warm a south-facing room.</dd></div>
  <div><dt>Visible Transmittance</dt><dd>How much daylight passes. Higher means brighter rooms.</dd></div>
  <div><dt>Air Leakage</dt><dd>How much air sneaks through the window itself. Lower is tighter.</dd></div>
  <div><dt>Low-E coating and argon</dt><dd>An invisible metallic layer that reflects radiant heat, and an inert gas between panes that insulates better than air, where offered.</dd></div>
  <div><dt>ENERGY STAR</dt><dd>Certified by climate zone and exact configuration. All of Wisconsin is in the Northern zone.</dd></div>
 </dl>
</div></section>

<section class="sec"><div class="wrap two">
 {ph("modern-farmhouse-windows", "ph--soft", cap="Window inspiration")}
 <div data-r>
  <p class="kicker">Made to measure</p>
  <h2>Custom window solutions</h2>
  <p>Almost every replacement window is built to the measured size of its opening. Some jobs ask for more: an arched window over the front door, an angled window under a cathedral ceiling, an opening far wider than usual, or a grille pattern that has to line up with the windows around it.</p>
  <p>For those, we take additional measurements, make a full-size template of curved openings when needed and go over the order drawing with you before anything is built. If an idea would require structural changes, you hear about it before any promise is made.</p>
  <p>{more("Custom window replacement", "/custom-window-replacement/")}</p>
 </div>
</div></section>

<section class="sec sec--linen"><div class="wrap two two--flip">
 <div data-r>
  <p class="kicker">Glass trouble</p>
  <h2>Window glass and foggy window problems</h2>
  <p>A haze or droplets that sit between two panes, out of reach from either side, means the seal around that glass unit has failed. A crack in either pane does the same. The sealed unit cannot be cleaned out or resealed.</p>
  <p>What comes next depends on the rest of the window. If the sash and frame are solid and the glass can be removed, a new glass unit alone may be the economical answer. If the frame is worn, or fogging is showing up all over the house, a complete new window is usually wiser. We always tell you which of those two jobs we are recommending and why.</p>
  <p>{more("Glass replacement and foggy windows", "/window-glass-replacement/")}</p>
 </div>
 {ph("fogged-glass", "ph--soft", cap="Illustrative example")}
</div></section>

<section class="sec"><div class="wrap lead-col">
 <div data-r><p class="kicker">Warning signs</p><h2>Common signs you may need new windows</h2>
 <p>Any one of these on its own may have a simple fix. Several on the same older windows usually mean replacement is worth pricing.</p></div>
 <ul class="signs" data-r>
  <li>A sash that will not stay open, or one that will not open at all</li>
  <li>A draft you can feel with the back of your hand on a windy day</li>
  <li>Cloudiness or droplets trapped between two panes</li>
  <li>Frost or puddles on the inside of the glass on cold mornings</li>
  <li>Soft, dark or crumbling wood at the sill and lower corners</li>
  <li>Paint that peels in the same spot every year</li>
  <li>Locks that no longer line up with their keepers</li>
  <li>Stains on the wall or trim underneath a window</li>
  <li>Single-pane glass, or storm windows you are tired of handling</li>
  <li>One side of the house that is always colder or hotter</li>
  <li>More street noise than seems reasonable</li>
  <li>Faded flooring or furniture near sunny windows</li>
 </ul>
</div></section>

<section class="sec sec--linen"><div class="wrap">
 <div class="head" data-r><p class="kicker">Straight talk</p><h2>Repair versus replacement</h2>
 <p>Not every window problem calls for a new window. The right answer depends on inspecting the window as a whole.</p></div>
 <div class="vs" data-r>
  <div><h3>{POINT_ICONS["tool"]}Often a contained problem</h3><ul>
   <li>One cracked or fogged sealed glass unit in an otherwise sound sash</li>
   <li>A broken lock, loose handle or stripped crank</li>
   <li>Flattened or torn weatherstripping</li>
   <li>A sash that needs adjusting or a new balance</li>
   <li>Failed caulk around a window that is otherwise in good shape</li>
  </ul></div>
  <div><h3>{POINT_ICONS["swap"]}Signs replacement makes sense</h3><ul>
   <li>Rot or deterioration spreading through frames and sills</li>
   <li>The same operating problems coming back after repairs</li>
   <li>Several parts failing on the same window</li>
   <li>Ongoing drafts and moisture damage around the opening</li>
   <li>Warped sashes, or older windows that perform poorly overall</li>
  </ul></div>
 </div>
 <p style="margin-top:24px" data-r>{more("Read the window problems guide", "/window-problems/")}</p>
</div></section>

<section class="sec"><div class="wrap">
 <div class="head" data-r><p class="kicker">Materials and glass</p><h2>Window materials and glass options</h2>
 <p>The frame material shapes how a window looks, how much care it needs and what it costs. Which materials we can order depends on the product lines available for your project, and we confirm that up front.</p></div>
 {FRAMES}
 <div class="two two--top" style="margin-top:44px">
  <div data-r><h3>Glass choices you may hear about</h3>
  <p>Single-pane glass belongs to older windows and is not used in modern replacement units. Current options start with double-pane insulated glass and build from there. What is offered depends on the product and manufacturer.</p></div>
  <dl class="gloss gloss--one" data-r>
   <div><dt>Low-E coatings</dt><dd>Reflect radiant heat while letting visible light through.</dd></div>
   <div><dt>Argon fill</dt><dd>An inert gas between panes that slows heat better than air.</dd></div>
   <div><dt>Tempered glass</dt><dd>Safety glass required in certain spots, such as near doors, floors and tubs.</dd></div>
   <div><dt>Laminated glass</dt><dd>Panes bonded to a tough interlayer for security and sound control.</dd></div>
   <div><dt>Privacy glass</dt><dd>Frosted or textured patterns for bathrooms and street-facing rooms.</dd></div>
  </dl>
 </div>
</div></section>

<section class="sec sec--pine"><div class="wrap">
 <div class="head" data-r><p class="kicker">How it works</p><h2>Our window installation process</h2>
 <p>Six steps from first phone call to final walkthrough.</p></div>
 <ol class="route" data-r>
  <li><h3>Consultation</h3><p>Your problem windows, preferred styles, comfort goals and budget.</p></li>
  <li><h3>Inspection</h3><p>Each opening measured; frame, sill and trim checked.</p></li>
  <li><h3>Selection</h3><p>Styles, frames, glass, colors and hardware compared.</p></li>
  <li><h3>Estimate</h3><p>Products, labor, removal and finishing, itemized in writing.</p></li>
  <li><h3>Installation</h3><p>Old units out, openings prepared, new windows set and sealed.</p></li>
  <li><h3>Walkthrough</h3><p>Every sash and lock checked with you, plus care guidance.</p></li>
 </ol>
 <p style="margin-top:34px" data-r>{more("See every step in detail", "/our-process/")}</p>
</div></section>

<section class="sec"><div class="wrap two">
 <div data-r>
  <p class="kicker">Installation</p>
  <h2>Why proper window installation matters</h2>
  <p>A window's rating describes how it performed in a lab. How it performs in your house depends on the thin gap between its frame and your wall, and on the care taken filling it.</p>
  <p>Set a window slightly out of square and the sashes bind and the locks never quite close. Leave the perimeter hollow and cold air travels behind the trim. Seal the exterior carelessly and rain finds its way into the wall, where it can do damage for years before anyone notices. Overfill the gap with the wrong foam and a vinyl jamb bows inward for good.</p>
  <p>Good installation is unglamorous work: accurate measurements, a properly prepared opening, shims in the right places, insulation and air sealing all the way around, careful flashing and sealing outside, and a test of every sash and lock before we call it done.</p>
 </div>
 {ph("installer-fastening-opening", "ph--arch", cap="Illustrative installation photography")}
</div></section>

<section class="band">
 <div class="band-img">{img("home-exterior-snow", sizes="100vw")}</div>
 <div class="wrap" data-r>
  <p class="kicker">Built for Wisconsin winters</p>
  <h2>Comfortable rooms, even in February</h2>
  <p>Tell us which windows bother you most. We will measure, explain the options that suit your home and show you exactly what each one costs.</p>
  <div class="btns">{btn("Get a Free Window Estimate", estimate=True)}{btn("Browse the Gallery", "/gallery/", kind="white")}</div>
 </div>
</section>

<section class="sec"><div class="wrap">
 <div class="head" data-r><p class="kicker">Budgeting</p><h2>Window replacement cost considerations</h2>
 <p>Two houses with the same number of windows can end up with very different estimates. These are the factors that make the difference. We do not post price lists, because a number without your measurements and choices behind it is only a guess.</p></div>
 {COSTS}
 <p class="note" data-r>Ask for an itemized estimate so you can see what each decision adds. When comparing quotes, make sure they cover the same number of windows, the same installation method and the same glass.</p>
</div></section>

<section class="sec sec--linen"><div class="wrap two">
 <div data-r>
  <p class="kicker">Aftercare</p>
  <h2>Window maintenance made simple</h2>
  <p>New windows need very little from you. A short routine in spring and fall keeps them sealing and operating as designed.</p>
  <ul>
   <li>Vacuum grit out of tracks and sills and wipe them with soapy water.</li>
   <li>Clear the small weep slots on the outside of each sill.</li>
   <li>Clean frames and glass with mild, non-abrasive products.</li>
   <li>Open and close every window, even the ones you rarely use.</li>
   <li>Check the exterior sealant line, especially at the bottom corners.</li>
   <li>Keep indoor humidity reasonable in winter to limit condensation.</li>
  </ul>
  <p>Your manufacturer's care instructions take priority, so keep that paperwork with your house records.</p>
 </div>
 {ph("screen-garden", "ph--soft")}
</div></section>

<section class="sec"><div class="wrap">
 <div class="head" data-r><p class="kicker">Working with us</p><h2>Why choose Menomonee Falls Window Replacement</h2></div>
 <div class="gains" data-r>
  <div>{POINT_ICONS["swap"]}<h3>A single focus</h3><p>Residential window replacement, start to finish. Nothing else competing for our attention.</p></div>
  <div>{POINT_ICONS["talk"]}<h3>Advice without pressure</h3><p>You hear the reasoning behind every recommendation and get time to think it over.</p></div>
  <div>{POINT_ICONS["doc"]}<h3>Clarity on paper</h3><p>Products, glass, installation method and finishing are all spelled out in your estimate.</p></div>
  <div>{POINT_ICONS["measure"]}<h3>Attention to detail</h3><p>Each opening measured on its own, and every sash and lock tested before we leave.</p></div>
 </div>
</div></section>

<section class="sec sec--linen"><div class="wrap two">
 <div data-r>
  <p class="kicker">Where we work</p>
  <h2>Serving the Village of Menomonee Falls</h2>
  <p>Menomonee Falls grew from a mill settlement on the Menomonee River into Wisconsin's most populous village, and its housing spans more than a century: older homes near the historic downtown, post-war subdivisions, the split-levels and ranches of the 1960s and 1970s, and newer neighborhoods toward the edges of the village.</p>
  <p>That variety means a wide range of windows, from wood double-hungs with storms to aluminum sliders, steel basement units and early double-pane casements. Many have been through decades of Wisconsin winters, humid summers and freeze-thaw cycles.</p>
  <p>We serve homes in Menomonee Falls, ZIP code 53051. Live nearby? Send us your address and we will tell you whether we can help.</p>
  <p>{more("Service area details", "/service-areas/")}</p>
 </div>
 <div data-r>{map_embed(h="420px")}</div>
</div></section>

<section class="sec"><div class="wrap lead-col">
 <div data-r><p class="kicker">FAQ</p><h2>Frequently asked questions</h2><p>Straight answers to what homeowners in Menomonee Falls ask us most.</p></div>
 <div data-r>{faq_block(faqs)}</div>
</div></section>

<section class="sec sec--linen" id="estimate-form"><div class="wrap two two--top">
 <div data-r>
  <p class="kicker">Free estimate</p>
  <h2>Request your window estimate</h2>
  <p class="lede">Share a few details about your windows and how you would like us to reach you. We will be in touch to arrange a time to measure.</p>
  <ul class="details">
   <li><span>Phone</span><span>{tel()}</span></li>
   <li><span>Serving</span><span>Menomonee Falls, Wisconsin</span></li>
   <li><span>Hours</span><span>{SITE["hours"]}</span></li>
  </ul>
 </div>
 <div class="form-panel" data-r>{lead_form("h")}</div>
</div></section>
'''
    return body, [faq_schema(faqs)]


def about():
    return page_head([("About", "/about/")], "About", "About Menomonee Falls Window Replacement",
        "We are a residential window replacement company serving Menomonee Falls, Wisconsin. Here is what we believe about the work and what you can expect when you call.", "dark-frames-garden-room") + f'''
<section class="sec"><div class="wrap lead-col">
 <div data-r><p class="kicker">Our focus</p><h2>One trade, done carefully</h2></div>
 <div class="measure" data-r>
  <p class="lede">Menomonee Falls Window Replacement exists for a single purpose: helping homeowners in the village choose, and then properly install, replacement windows.</p>
  <p>We keep that focus on purpose. A window replacement involves more choices than most people expect: operating style, frame material, glass coatings and fills, grille patterns, hardware, and whether to install inside the old frame or replace it entirely. Giving each of those choices proper attention is easier when windows are all we do.</p>
  <p>Our projects range from a single cracked or stuck window to phased projects and complete homes. We also assess foggy and broken glass, and when a new glass unit or a simple repair is the more sensible answer, we say so.</p>
  <p class="note">Company details such as ownership, founding year, licensing and insurance will be added here once supplied and verified. <span class="ph-tag">Placeholder</span></p>
 </div>
</div></section>
<section class="sec sec--linen"><div class="wrap">
 <div class="head" data-r><p class="kicker">What guides us</p><h2>How we approach every project</h2></div>
 <div class="two two--top">
  <div data-r>
   <h3>The installation is the product</h3>
   <p>People shop for windows by brand and glass, but most of the problems we are called to fix trace back to how a window was put in. So we treat the unglamorous parts as the main event: careful measuring, a properly prepared opening, shims in the right places, a sealed and insulated perimeter, flashing that sends water outward and a final test of every sash and lock.</p>
   <h3>Recommending what the house needs</h3>
   <p>Our product selection philosophy starts with the opening and the room, not with a brochure. We look at published NFRC ratings and at how each window is built, and if a premium upgrade will not make a noticeable difference in a particular spot, we say so.</p>
   <h3>Explaining before selling</h3>
   <p>Customer education is part of every visit. Insert or full-frame, two panes or three, repair or replace: we walk through the reasoning so the decision you make is informed and genuinely yours.</p>
  </div>
  <div data-r>
   <h3>The first visit is mostly listening</h3>
   <p>Our consultation process begins with your questions, not our catalog. Which windows annoy you, what you hope will change, how long you expect to stay in the house: those answers shape everything we suggest afterwards.</p>
   <h3>Thinking about installation early</h3>
   <p>Window installation considerations come up before pricing, not after. We check frames, sills, access and trim so the estimate reflects the real job. If removing an old window reveals something unexpected, work pauses until we have talked it through with you.</p>
   <h3>Keeping you informed</h3>
   <p>Customer communication is simple but easy to get wrong. You get an itemized estimate in writing, a realistic timeline, one clear point of contact and a call if anything changes along the way.</p>
  </div>
 </div>
</div></section>
<section class="sec"><div class="wrap two">
 {ph("porch-home-windows", "ph--arch", cap="Window inspiration")}
 <div data-r><p class="kicker">Local</p><h2>Rooted in Menomonee Falls</h2>
 <p>We work in the Village of Menomonee Falls and know its housing well: older homes near downtown, post-war colonials and ranches, split-levels from the 1960s and 1970s, and newer subdivisions whose original windows are now starting to age. We also know what our winters and summers ask of a window.</p>
 <p>See our <a href="/service-areas/">service area</a> page for coverage details, or read through <a href="/our-process/">our process</a> from first visit to final walkthrough.</p>
 <div class="btns">{btn("Get a Free Window Estimate", estimate=True)}{btn("Contact Us", "/contact/", kind="line")}</div></div>
</div></section>''' + cta_block()


def process():
    steps = [
        ("Free window consultation", "couple-measuring-window",
         "We start by getting to know the project, in person or by phone. Nothing is recommended until we understand what you want. It helps to think about:",
         ["Existing window problems you have noticed, from drafts to fog to sashes that stick", "The number of windows involved, now or over a few seasons", "Desired window styles, and any you would like to get away from", "Comfort concerns, such as a bedroom that is cold every winter", "Energy efficiency priorities and how much weight you give them", "Your preferred appearance, inside and out", "A project budget you are comfortable with"],
         "The consultation is free and carries no obligation. Its only purpose is to give us enough to make suggestions that genuinely fit your home."),
        ("Window inspection and measurements", "tape-measure-frame",
         "Next we look closely at every window on the list and measure each one separately. Because replacement windows are built to order, this is where fit is won or lost. For each opening we note:",
         ["Existing window dimensions, taken in several places", "Opening conditions, including whether it is square and level", "Frame condition, such as soft wood, cracks or movement", "Sill condition and whether it still sheds water", "Wall conditions visible around the opening", "Window configuration and how it currently operates", "Interior and exterior trim details", "Potential installation complications like tight access, masonry or nearby wiring"],
         "These findings decide, window by window, whether an insert installation or a full-frame replacement is the right method."),
        ("Product selection", "frame-corner-cutaway",
         "Then comes the enjoyable part: choosing what goes in. Together we compare:",
         ["Window styles that suit each opening and room", "Frame materials and their trade-offs", "Glass packages, from double-pane to triple-pane", "Colors and finishes inside and out", "Hardware finishes and screen types", "Energy performance, using the NFRC label values", "Available configurations and grille layouts", "The project costs attached to each choice"],
         "We bring samples where we can, and we explain differences in everyday language rather than brochure terms."),
        ("Written project estimate", "installer-checking-opening",
         "You receive a detailed estimate in writing. It should let you see exactly what you are paying for and compare it fairly with any other quote. Ours spells out:",
         ["The number of windows", "The selected product for each opening", "Window dimensions and configurations", "Installation labor and the method for each window", "Removal and disposal of existing windows", "Interior and exterior finishing work", "Additional repairs we expect, if any"],
         "If hidden damage turns up once a window is out, we stop, show you, and agree any change before work continues."),
        ("Window installation", "crew-carrying-window",
         "Once your windows are delivered, we book the installation. Every opening follows the same basic sequence:",
         ["Prepare the work area", "Protect nearby surfaces, floors and furnishings", "Remove the existing window", "Inspect the opening once it is exposed", "Prepare the installation area, correcting the sill or framing where needed", "Fit the replacement window and confirm it is level, plumb and square", "Secure the window as the manufacturer specifies", "Insulate and seal the gaps around the frame", "Install the trim needed inside and out", "Check that every sash operates smoothly", "Do a final inspection and clean up"],
         "We usually work one opening at a time, so no part of the house stays open to the weather for long."),
        ("Final walkthrough", "window-lock-handle",
         "Before anyone packs up, we walk the project with you:",
         ["Window operation checks on every sash, including tilting where available", "Locking mechanism checks on every lock and latch", "A sealing inspection, inside and out", "An appearance review of trim and finishes", "A customer walkthrough to note anything that needs attention", "Maintenance guidance for cleaning and care"],
         "We also hand over the manufacturer's product and warranty documents for your windows."),
    ]
    lis = ""
    for h, im, intro, items, out in steps:
        lis += '<li><div data-r><h2>%s</h2><p>%s</p><ul>%s</ul><p>%s</p></div>%s</li>' % (h, intro, "".join("<li>%s</li>" % i for i in items), out, ph(im, "", sizes="(max-width: 860px) 100vw, 50vw"))
    return page_head([("Our Process", "/our-process/")], "How it works", "Our Window Replacement and Installation Process",
        "Six clear steps take you from a first conversation about your windows to a final walkthrough of the finished work. Here is what happens at each stage and what we pay attention to.", "installer-measuring-glass", cap="Illustrative installation photography") + f'''
<section class="sec" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap"><ol class="stage">{lis}</ol>
<p class="note">Specific installation warranties, certifications and scheduling terms will be set out in your written agreement. We do not make general claims about them here.</p></div></section>''' + cta_block("Ready for step one?", "A free consultation and measurement is where every project begins. Tell us about your windows and we will take it from there.")


def areas():
    return page_head([("Service Areas", "/service-areas/")], "Where we work", "Window Replacement Service Area: Menomonee Falls, Wisconsin",
        "We serve homeowners throughout the Village of Menomonee Falls in Waukesha County. Here is our coverage and how local homes and weather shape the windows we recommend.", "suburban-two-story") + f'''
<section class="sec"><div class="wrap two two--top">
 <div data-r>
  <p class="kicker">Primary service area</p><h2>The Village of Menomonee Falls</h2>
  <p>Our work is centered on Menomonee Falls, a village in northeastern Waukesha County on the northwest edge of the Milwaukee area. With roughly 38,500 residents at the 2020 census, it is the most populous village in Wisconsin.</p>
  <p>We serve residential addresses throughout the village, from older neighborhoods near the historic downtown and the Menomonee River to the subdivisions that grew up around them in the decades after the Second World War and the newer developments beyond.</p>
  <ul class="details">
   <li><span>Village</span><span>Menomonee Falls, Wisconsin</span></li>
   <li><span>County</span><span>Waukesha County</span></li>
   <li><span>ZIP code</span><span>53051 (53052 is used for post office boxes)</span></li>
   <li><span>Services</span><span><a href="/replacement-windows/">Residential window replacement</a> and installation</span></li>
  </ul>
 </div>
 <div data-r>{map_embed(h="460px")}</div>
</div></section>
<section class="sec sec--linen"><div class="wrap lead-col">
 <div data-r><p class="kicker">Local knowledge</p><h2>What Menomonee Falls homes ask of their windows</h2></div>
 <div class="measure" data-r>
  <h3>A long building history</h3>
  <p>The village was incorporated in 1892 around a mill settlement on the Menomonee River. It grew into a suburb after the Second World War, when Hiawatha Heights was developed; it is often described as the first subdivision in Wisconsin approved by the Federal Housing Administration. Ranches, split-levels and colonials followed for decades, and new neighborhoods are still being built today.</p>
  <p>Each era left different windows behind: wood double-hungs and storms on older homes, aluminum sliders and big picture windows on post-war ranches, steel basement units almost everywhere, early double-pane casements on homes from the 1970s and 1980s, and half-rounds over the entries of larger houses from the 1990s on.</p>
  <h3>A demanding climate</h3>
  <p>Southeastern Wisconsin brings long, cold winters with regular subzero nights, warm and humid summers, and plenty of freeze-thaw cycles and wind-driven rain in between. Windows here need to insulate well, seal tightly against wind, shed water reliably and handle a wide temperature range. Those needs guide the frames and glass we suggest and the care we take with sealing and flashing.</p>
  <h3>Typical projects</h3>
  <p>Common jobs in the village include replacing fogged double-pane units from the 1980s and 1990s, retiring single-pane windows and storms, swapping aluminum sliders that frost over in winter, renewing bay windows with cold seats and replacing rusted basement windows.</p>
 </div>
</div></section>
<section class="sec"><div class="wrap lead-col">
 <div data-r><p class="kicker">Nearby</p><h2>Live outside the village?</h2></div>
 <div class="measure" data-r>
  <p>We have not listed neighboring communities because we only name places we know we can serve reliably. If your home is near Menomonee Falls, please <a href="/contact/">get in touch</a> with your address or ZIP code and we will let you know promptly whether you are within our coverage.</p>
  <p class="note">Additional service areas will be listed here once confirmed. <span class="ph-tag">Placeholder</span></p>
  <div class="btns">{btn("Check My Address", estimate=True)}{btn("Contact Us", "/contact/", kind="line")}</div>
 </div>
</div></section>''' + cta_block()


def contact():
    side = '<p>Prefer the phone? Call %s and tell us what you are seeing.</p>' % tel()
    return page_head([("Contact", "/contact/")], "Contact", "Request a Free Window Estimate in Menomonee Falls",
        "Send us a few details about your windows, or call. We will follow up to arrange a convenient time to measure and talk through your options.", None, side=side) + f'''
<section class="sec" style="padding-top:clamp(36px,5vw,64px)"><div class="wrap two two--top">
 <div class="form-panel" data-r><h2 style="font-size:1.7rem">Estimate request</h2>{lead_form("c")}</div>
 <div data-r>
  <p class="kicker">Reach us</p><h2>Contact details</h2>
  <ul class="details">
   <li><span>Phone</span><span>{tel()} <span class="ph-tag">placeholder</span></span></li>
   <li><span>Email</span><span><a href="mailto:{SITE["email"]}">{SITE["email"]}</a> <span class="ph-tag">placeholder</span></span></li>
   <li><span>Hours</span><span>{SITE["hours"]} <span class="ph-tag">placeholder</span></span></li>
   <li><span>Service area</span><span>Menomonee Falls, Wisconsin (ZIP 53051). Nearby? Ask us. See <a href="/service-areas/">service areas</a>.</span></li>
  </ul>
  <h3 style="margin-top:34px">What happens next</h3>
  <ol><li>We contact you the way you prefer to learn more about the project.</li><li>We arrange a visit to inspect and measure your windows.</li><li>You receive a written, itemized estimate to review in your own time.</li></ol>
  <p>{more("Our full process", "/our-process/")}</p>
  <div style="margin-top:26px">{map_embed(h="320px")}</div>
 </div>
</div></section>
<section class="cta"><div class="wrap"><div class="cta-box"><div><h2>Would you rather just talk?</h2><p>Call and describe what is happening with your windows. Questions are welcome before you book anything.</p></div><div class="btns"><a class="btn btn--copper" href="tel:{T}">{PHONE} Call {P}</a></div></div></div></section>'''


PROBLEM_FAQS = [
    ("My windows fog up on the inside every winter morning. Should I worry?", "Light condensation on the room side during a deep cold snap is fairly normal, especially in kitchens, bathrooms and bedrooms. If it happens daily, turns to frost or runs down onto the sill, it is worth a look, and moisture trapped between the panes always means a failed seal."),
    ("Is a soft sill a reason to replace the whole window?", "Not automatically. Shallow decay can sometimes be repaired by a carpenter. If the rot has spread into the frame or the framing below it, the window usually needs to come out so the opening can be fixed. We tell you what we find and whether that repair falls within our work."),
    ("The window only leaks in heavy, windy storms. Why?", "Sideways rain reaches places a gentle shower never does: a crack in the caulk, flashing above the window that was lapped the wrong way, or weep slots that are blocked. The cause may not be the window at all, which is why we inspect the whole opening."),
    ("Will you fix my window instead of replacing it?", "We replace windows; that is our trade. But we give an honest read of every problem window and will tell you when a repair is all it needs. Ask about a specific repair and we will say whether it is something we take on or point you toward a better-suited trade."),
]


def problems():
    blocks = [
        ("Window frame and sill problems", "rusted-hinge-frame",
         "Take a screwdriver and gently press the wood at the bottom corners of an older window. If the tip sinks in, you have found the most common frame problem we see. Others to look for:",
         ["<b>Rotted wood frames.</b> Decay usually begins where water lingers longest, at the lower corners and along the bottom rail.", "<b>Damaged sills.</b> Splits, soft patches, or a sill that has settled so it tilts toward the house instead of away.", "<b>Peeling paint.</b> When the same patch flakes off year after year, moisture is usually working through from behind.", "<b>Water damage.</b> Brown marks or bubbling paint on the trim and drywall under the window.", "<b>Cracked frames.</b> Splits in wood members, or cracks in a vinyl or fiberglass frame.", "<b>Warped components.</b> A sash or frame that has twisted out of true and no longer closes evenly.", "<b>Frame deterioration.</b> Rust on steel, pitting on aluminum or corner joints pulling apart."],
         "A little surface rot can sometimes be cut out and patched. When decay has reached the parts of the frame that hold the window in the wall, a new window is the dependable fix, usually installed full-frame so the opening underneath can be inspected and repaired. Paint is very good at hiding soft wood, so we probe rather than judge by looks."),
        ("Drafty window problems", "caulk-gun-sill",
         "On a windy January day, hold the back of your hand near the edges of a closed window, or watch the flame of a candle. Movement tells you air is getting through. The usual paths:",
         ["<b>Air leaks.</b> Gaps where two sashes meet or where a sash meets the frame.", "<b>Worn weatherstripping.</b> Seals that have been crushed flat, torn or lost entirely.", "<b>Improper sealing.</b> Cracked exterior caulk, or a hollow cavity hidden behind the interior trim.", "<b>Poor window fit.</b> A window that was undersized from the start, or a frame that has shifted out of square.", "<b>Cold drafts.</b> Sometimes there is no leak at all: air chilled by cold glass slides down to the floor and feels like one."],
         "Fresh weatherstripping and caulk cost little and are worth trying on windows that are otherwise healthy. When the sashes rattle in worn frames, or the glass itself is the cold surface, those fixes only go so far and real winter comfort usually means new windows. A visit on a cold, breezy day is the most revealing time for an inspection."),
        ("Window hardware and operation problems", "latch-screwdriver",
         "Windows are meant to open easily and lock securely. When they stop doing either, it is more than an annoyance, especially in a bedroom. Common culprits:",
         ["<b>Broken locks.</b> The lock may be fine and the sash simply out of line with it.", "<b>Damaged handles.</b> Wobbly or snapped levers and crank handles.", "<b>Faulty cranks.</b> Stripped gears inside casement and awning operators.", "<b>Sticking windows.</b> Built-up paint, swollen wood, grit in the tracks or a frame that has racked.", "<b>Broken balances.</b> Double-hung sashes that slam down or refuse to stay raised.", "<b>Misaligned sashes.</b> Uneven gaps around the sash and spots where it rubs.", "<b>Difficulty opening and closing.</b> Often a combination of the problems above."],
         "If the manufacturer still makes parts for your window, replacing a lock, crank or balance can be a sensible fix. When the same window keeps breaking, or parts are no longer made, a new window starts to make more sense than another repair."),
        ("Leaking window problems", "rain-glass-dark-frame",
         "Water showing up indoors near a window is worth acting on quickly. By the time you can see it, it has usually been getting in for a while. Things to note:",
         ["<b>Water intrusion.</b> Drips at the head, puddles on the sill or damp trim after a storm.", "<b>Damaged seals.</b> Failed glazing seals or sash weatherstripping.", "<b>Deteriorated exterior caulking.</b> Sealant that has shrunk away from the siding or cracked through.", "<b>Flashing considerations.</b> Flashing above the window that is missing or overlapped the wrong way, sending water behind the siding.", "<b>Damaged sills.</b> Cracks, or a slope that holds water rather than shedding it.", "<b>Moisture around the opening.</b> Stains, soft drywall or a musty smell near the window."],
         "Not every window leak starts at the window. Gutters, roof edges and siding can all deliver water to an opening. We look at the whole picture and tell you if the source seems to be elsewhere. Where water has already done serious damage around a window, replacing it with properly lapped flashing is usually the right repair."),
    ]
    secs = ""
    for i, (h, im, intro, items, out) in enumerate(blocks):
        secs += '<section class="sec%s"><div class="wrap two two--top%s"><div class="prose" data-r id="%s"><h2>%s</h2><p>%s</p><ul>%s</ul><p>%s</p></div>%s</div></section>' % (
            " sec--linen" if i % 2 else "", " two--flip" if i % 2 else "", slugify(h), h, intro, "".join("<li>%s</li>" % x for x in items), out, ph(im, "ph--soft", cap="Illustrative example"))
    return page_head([("Window Problems", "/window-problems/")], "Homeowner guide", "Common Window Problems and When Replacement Makes Sense",
        "Rotted sills, drafts, stuck sashes and leaks each have recognizable causes. This guide explains them and helps you judge whether a repair is likely to be enough or replacement is worth considering.", "peeling-paint-wood", cap="Illustrative example") + secs + f'''
<section class="sec"><div class="wrap">
 <div class="head" data-r><p class="kicker">Repair or replace</p><h2>Repair versus replacement: how to think it through</h2>
 <p>Replacing windows is what we do, yet a fair share of the problem windows we look at need something smaller. Whether a repair will hold up depends on the condition of the whole window, which only an inspection can tell you.</p></div>
 <div class="vs" data-r>
  <div><h3>{POINT_ICONS["tool"]}Problems that may be localized</h3><p>Each of these can affect a single part of a window that is otherwise in decent shape.</p><ul>
   <li>A broken insulated glass unit</li><li>Damaged window hardware</li><li>Loose handles</li><li>Worn weatherstripping</li><li>Minor operating problems</li><li>A localized seal problem</li></ul></div>
  <div><h3>{POINT_ICONS["swap"]}Reasons to consider replacement</h3><p>When these show up, the window as a whole is usually wearing out and repairs rarely last.</p><ul>
   <li>Extensive frame deterioration</li><li>Repeated operating problems</li><li>Multiple damaged components</li><li>Persistent drafts</li><li>Severe distortion of the window</li><li>Older windows with poor overall performance</li><li>Extensive moisture damage</li></ul></div>
 </div>
 <div class="two two--top" style="margin-top:44px">
  <div data-r><h3>Five questions worth asking</h3><ul><li>Can parts for this window still be bought, and from whom?</li><li>Is one part failing, or several at once?</li><li>Does the wood at the sill and lower corners feel firm?</li><li>Are other windows in the house showing the same symptoms?</li><li>Would you be happy with this window for another ten years if it were repaired?</li></ul></div>
  <div data-r><h3>What our inspection covers</h3><p>We open, close and lock each window, look at the weatherstripping and the glass seals, probe the frame and sill, check the caulk outside and look for water stains inside and out. You get a plain summary of what we saw and which way we would lean. When a repair is the better answer, we tell you, along with whether it is work we do or work for another trade.</p>
  <p>{more("Glass replacement and foggy windows", "/window-glass-replacement/")}</p></div>
 </div>
</div></section>
<section class="sec sec--linen"><div class="wrap lead-col"><div data-r><p class="kicker">FAQ</p><h2>Window problem questions</h2></div><div data-r>{faq_block(PROBLEM_FAQS)}</div></div></section>''' + cta_block("Not sure what you are looking at?", "Describe the problem and we will inspect the window and give you a straight assessment."), [faq_schema(PROBLEM_FAQS)]


def styles_hub(SV):
    order = ["double-hung-windows", "casement-windows", "sliding-windows", "picture-windows", "bay-and-bow-windows", "awning-windows", "garden-windows", "basement-windows"]
    by = {s["slug"]: s for s in SV}
    rel = "".join('<a href="/%s/">%s<b>%s</b><span>%s</span></a>' % (k, ph(by[k]["hero"], "", sizes="(max-width: 820px) 100vw, 33vw", reveal=False), by[k]["name"], by[k]["short"]) for k in order)
    comp = table("How the styles compare", ["Style", "Operation", "Airflow", "Where it shines", "Watch for"], [
        ['<a href="/double-hung-windows/">Double-hung</a>', "Upper and lower sashes slide vertically", "Half the opening, top or bottom", "Colonials and Cape Cods, openings next to porches", "Meeting rail sits across the view"],
        ['<a href="/casement-windows/">Casement</a>', "Crank swings the sash out on side hinges", "Nearly the full opening", "Kitchen sinks, narrow openings, view walls", "Clearance needed for the sash outside"],
        ['<a href="/sliding-windows/">Sliding</a>', "Sash rolls left or right on a track", "Half the opening", "Ranches and split-levels with long, low openings", "Tracks need regular vacuuming"],
        ['<a href="/picture-windows/">Picture</a>', "Fixed glass", "None", "Daylight and views, centerpiece of combinations", "Needs operating windows nearby for air"],
        ['<a href="/bay-and-bow-windows/">Bay and bow</a>', "Several units projecting from the wall", "Via the side or end units", "Breakfast nooks, living rooms, front elevations", "Support, small roof and an insulated seat"],
        ['<a href="/awning-windows/">Awning</a>', "Top-hinged sash pushes out from the bottom", "Good, even in a light shower", "Bathrooms, transoms, below fixed glass", "Practical only in modest sizes"],
        ['<a href="/garden-windows/">Garden</a>', "Glass box with vented side panels", "Modest", "Over kitchen sinks, indoor herb growing", "Exposed on five sides"],
        ['<a href="/basement-windows/">Basement</a>', "Hopper, slider, awning or fixed", "Varies", "Foundation walls", "Egress needs separate verification"],
    ])
    return page_head([("Window Styles", "/window-styles/")], "Style guide", "Window Styles and Configurations",
        "Eight window styles, each with its own way of opening, ventilating and framing a view. Use this guide to shortlist the right style for each room before your consultation.", "beamed-room-black-grilles") + f'''
<section class="sec"><div class="wrap"><div class="head" data-r><p class="kicker">Browse</p><h2>Choose a window style</h2></div><div class="rel" data-r style="row-gap:40px">{rel}</div></div></section>
<section class="sec sec--linen"><div class="wrap"><div class="head" data-r><p class="kicker">Side by side</p><h2>Comparing the styles</h2><p>A quick reference. Each linked page goes into detail on configurations, hardware, glass and installation.</p></div>{comp}
<p class="note" data-r>Most homes use a mix. Match each style to its opening and room, then keep frame color, grille pattern and hardware consistent so the house reads as a whole.</p></div></section>
<section class="sec"><div class="wrap two">{ph("sunroom-divided-lites", "ph--arch", cap="Window inspiration")}<div data-r><p class="kicker">Next</p><h2>Then choose the frame and glass</h2><p>Once the style is settled, two more choices shape performance and price: the frame material and the glass package.</p><div class="btns">{more("Vinyl frames", "/vinyl-replacement-windows/")}{more("Energy-efficient glass", "/energy-efficient-windows/")}{more("Custom shapes", "/custom-window-replacement/")}</div></div></div></section>''' + cta_block()


GALLERY = [
    ("double-hung", "Double-Hung Windows", ["double-hung-flower-boxes", "double-hung-sitting-room", "double-hung-street-view", "double-hung-lap-siding", "double-hung-houseplants", "colonial-home-shutters"]),
    ("casement", "Casement Windows", ["casement-bedroom-pasture", "casement-open-garden", "casement-sunset-living-room", "window-lock-handle"]),
    ("sliding", "Sliding Windows", ["sliding-windows-stucco", "wide-windows-living-room", "black-frame-glass-living", "slider-track-repair"]),
    ("picture", "Picture Windows", ["picture-window-seat", "fixed-glass-woodland", "tall-fixed-window", "glass-wall-open-plan", "garden-view-glass-room"]),
    ("bay-bow", "Bay and Bow Windows", ["bay-window-cushioned-seat", "bay-window-breakfast-nook", "bow-window-five-panel", "tan-home-bay-window", "angled-bay-plants", "rounded-window-room"]),
    ("vinyl", "Vinyl Replacement Windows", ["vinyl-sash-install", "grid-windows-green-siding", "vinyl-profile-section", "basement-window-brick", "awning-windows-open"]),
    ("energy", "Energy-Efficient Windows", ["icicles-window", "snowy-window-pair", "open-window-snowy-yard", "glass-shop-inspection", "two-pane-sample", "home-exterior-snow"]),
    ("triple", "Triple-Pane Windows", ["three-pane-sample", "frame-corner-cutaway"]),
    ("modern", "Modern Residential Windows", ["window-replacement-hero", "modern-farmhouse-windows", "gabled-home-black-windows", "porch-home-windows", "colonial-gray-siding", "contemporary-brick-home", "suburban-two-story", "ranch-home-windows", "beamed-room-black-grilles", "bedroom-tree-view", "kitchen-sink-window", "sunroom-divided-lites", "dark-frames-garden-room", "deck-view-interior"]),
    ("install", "Window Installation", ["installer-fastening-opening", "crew-carrying-window", "cordless-driver-frame", "safety-vest-sash", "checking-new-row", "installer-measuring-glass", "interior-sealant-bead", "tool-belt-new-windows", "tape-measure-frame"]),
]
LABEL = {"double-hung": "Window styles", "casement": "Window styles", "sliding": "Window styles", "picture": "Window styles", "bay-bow": "Window styles",
         "vinyl": "Product examples", "energy": "Product examples", "triple": "Product examples", "modern": "Window inspiration", "install": "Installation examples"}


def gallery():
    figs = ""; n = 0
    for cat, label, keys in GALLERY:
        for k in keys:
            alt = IMAGES[k][1]; n += 1
            figs += ('<figure data-cat="%s"><button type="button" data-full="%s.webp" aria-label="Enlarge: %s">%s</button>'
                     '<figcaption><small>%s · %s</small>%s</figcaption></figure>') % (cat, src(k), e(alt), img(k, sizes="(max-width: 520px) 100vw, (max-width: 900px) 50vw, 33vw"), LABEL[cat], label, e(alt))
    filt = '<button type="button" data-cat="all" aria-pressed="true">All</button>' + "".join('<button type="button" data-cat="%s" aria-pressed="false">%s</button>' % (c, l) for c, l, _ in GALLERY)
    return page_head([("Gallery", "/gallery/")], "Gallery", "Window Styles and Inspiration Gallery",
        "Browse window styles, product details and installation photography to gather ideas for your own home. Filter by category and select any photo to see it larger.", None,
        side='<p>These are licensed, illustrative photographs chosen to show window styles and ideas. They are not presented as completed Menomonee Falls Window Replacement projects.</p>') + f'''
<section class="sec" style="padding-top:clamp(32px,4vw,52px)"><div class="wrap">
 <div class="filters" role="group" aria-label="Filter the gallery">{filt}</div>
 <p class="muted gal-count" aria-live="polite">{n} images</p>
 <div class="masonry">{figs}</div>
</div></section>
<div class="lb" role="dialog" aria-modal="true" aria-label="Image viewer" aria-hidden="true"><button type="button" class="lb-x" aria-label="Close">×</button><button type="button" class="lb-p" aria-label="Previous image">‹</button><img src="" alt=""><button type="button" class="lb-n" aria-label="Next image">›</button><p></p></div>''' + cta_block("Spotted a style you like?", "Tell us which windows caught your eye and we will show you what is available for your openings.")


def privacy():
    return page_head([("Privacy Policy", "/privacy-policy/")], "Privacy", "Privacy Policy", "How information you send through this website is handled.", None, side="") + f'''
<section class="sec" style="padding-top:clamp(28px,4vw,48px)"><div class="wrap"><div class="prose">
<p class="note">This is a plain-language starting draft. Please have it reviewed and completed with the business's verified details before launch. <span class="ph-tag">Placeholder</span></p>
<h2>Information you give us</h2>
<p>When you use the estimate request forms, you may provide your name, phone number, email address, ZIP code, details about your windows and project, and how you prefer to be contacted. We use this information only to respond to your request, arrange a consultation and prepare an estimate.</p>
<h2>How information is sent</h2>
<p>Form submissions are delivered through a third-party form processing service once one is configured. That provider's own privacy terms apply to the data it handles on our behalf.</p>
<h2>Sharing</h2>
<p>We do not sell your personal information. We do not share it with third parties for their marketing.</p>
<h2>Maps and embedded content</h2>
<p>Pages on this site include an embedded Google Map. When it loads, Google may collect information according to its own privacy policy.</p>
<h2>Your choices</h2>
<p>You can ask us to update or delete the contact information you have sent by calling {tel()} or emailing <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>.</p>
</div></div></section>'''


def notfound():
    return f'''<section class="phead" style="padding-bottom:clamp(60px,8vw,110px)"><div class="wrap"><p class="kicker">Page not found</p><h1>That page is not here</h1>
<p class="lede">The link may be out of date. One of these should help.</p>
<div class="btns">{btn("Home", "/")}{btn("Replacement Windows", "/replacement-windows/", kind="line")}{btn("Contact", "/contact/", kind="line")}</div></div></section>'''
