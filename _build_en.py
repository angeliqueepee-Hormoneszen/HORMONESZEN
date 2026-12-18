# English version of the Hormones Zen site (hormoneszen.com/en/)
# python3 _build_en.py  -> writes the HTML pages into en/
# Same layout and photos as the French site built by _build.py: only the text is translated.
import json, os, re

SITE = 'https://hormoneszen.com/'
MAIL = 'contact@hormoneszen.com'
MAIL_AT = 'ateliers@hormoneszen.com'
MAIL_PR = 'presse@hormoneszen.com'
WA = '33763562515'
WA_TXT = '+33 7 63 56 25 15'
# HelloAsso links: same values as in _build.py ('' = "coming soon" button)
HA_ADH = ''
HA_DON = ''
HA_PAGE = 'https://www.helloasso.com/associations/hormoneszen'
RNA = 'W751286329'
SIEGE = '88 boulevard Saint-Germain, 75005 Paris, France'
OUT = 'en'
A = '../assets/'   # assets live at the site root

NAV = [('index.html', 'Home'), ('association.html', 'About us'), ('ateliers.html', 'Workshops & events'), ('nyango.html', 'Nyango'),
       ('partenaires.html', 'Partners & press'), ('soutenir.html', 'Support us')]

# Icons copied from the French build so both versions stay identical
_src = open('_build.py', encoding='utf-8').read()
_svgs = re.findall(r'<svg.*?</svg>', _src)
def _svg(marker):
    return next(x for x in _svgs if marker in x)
ICO = {
    'heart': _svg('M12 21s-7.5-4.6'),
    'mail': _svg('M3 6h18v12H3z'),
    'wa': _svg('A10 10 0 1 0 12 2z'),
    'android': _svg('M17.6 9.5'),
    'wa2': _svg('A10 10 0 1012 2z'),
    'globe': _svg('circle cx="12"'),
    'play': _svg('M8 5v14l11-7z'),
}
FR_NOTE = ' <span class="mini">(in French)</span>'


def mail(a=MAIL, subject=''):
    q = ('?subject=' + subject.replace(' ', '%20')) if subject else ''
    return f'<a href="mailto:{a}{q}">{a}</a>'


def ha_btn(url, label, cls='btn btn-p'):
    if url:
        return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener">{ICO["heart"]}{label}</a>'
    return f'<a class="{cls}" href="contact.html">{ICO["heart"]}{label}<small>coming soon on HelloAsso, write to us</small></a>'


def page(fname, title, desc, body, current=None, body_class=''):
    url = SITE + 'en/' + ('' if fname == 'index.html' else fname)
    fr_url = SITE if fname == 'index.html' else SITE + fname
    nav = ''.join(f'<a href="{h}"' + (' aria-current="page"' if h == (current or fname) else '') + f'>{t}</a>' for h, t in NAV)
    ld = ''
    if fname == 'index.html':
        ld = '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "NGO", "name": "Hormones Zen",
            "alternateName": "Association Hormones Zen", "url": url,
            "logo": SITE + "assets/img/hormoneszen-logo-complet.png",
            "description": "French non-profit association for education and prevention in women’s hormonal health: workshops, talks and women’s circles, from adolescence to menopause.",
            "email": MAIL, "address": {"@type": "PostalAddress", "streetAddress": "88 boulevard Saint-Germain", "postalCode": "75005", "addressLocality": "Paris", "addressCountry": "FR"},
            "founder": {"@type": "Person", "name": "Angélique Epee"},
            "sameAs": ["https://www.instagram.com/hormoneszen", "https://www.tiktok.com/@hormoneszen", "https://www.facebook.com/profile.php?id=61575293000595", "https://www.youtube.com/@HormoneZen"]
        }, ensure_ascii=False) + '</script>\n'
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#F7FBF6">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="fr" href="{fr_url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="x-default" href="{fr_url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_GB">
<meta property="og:locale:alternate" content="fr_FR">
<meta property="og:site_name" content="Hormones Zen">
<meta property="og:image" content="{SITE}assets/img/hormoneszen-logo-complet.png">
<link rel="icon" href="../favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="48x48" href="../favicon.png?v=3">
<link rel="icon" type="image/png" sizes="192x192" href="../icon-192.png">
<link rel="apple-touch-icon" href="../assets/img/hz-icon-180.png?v=3">
<link rel="stylesheet" href="{A}site.css?v=7">
<style>
.hz-logo{{width:100%;max-width:380px;}}
.mini{{font-size:.95rem;color:var(--muted)}}
.g2{{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){{.g2{{grid-template-columns:1fr}}}}
.p-hero .wrap.narrow{{display:block}}
.card .btns{{margin-top:14px}}
.hero-logo{{background:transparent;box-shadow:none;border:0;padding:0;text-align:center}}
.portrait figcaption{{white-space:normal;width:max-content;max-width:88%}}
.portrait figcaption span{{display:block}}
.facts{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:26px}}
.facts div{{background:var(--white);border-radius:var(--r);padding:20px;box-shadow:var(--shadow)}}
.facts b{{display:block;font-family:Lora,serif;font-size:1.9rem;color:var(--forest)}}
@media (max-width:720px){{.facts{{grid-template-columns:1fr}}}}
.tl{{list-style:none;padding:0;margin:20px 0 0}}
.tl li{{display:grid;grid-template-columns:110px 1fr;gap:18px;padding:18px 0;border-top:1px solid var(--ivory-2)}}
.tl .d{{font-family:Lora,serif;font-weight:700;color:var(--forest)}}
.tl-v li{{grid-template-columns:220px 1fr;align-items:start}}
.tl-v .tl-pic img{{display:block;width:100%;height:auto;border-radius:14px;box-shadow:0 6px 18px rgba(14,70,48,.18)}}
.tl-v .d{{display:block;margin-bottom:6px}}
@media (max-width:560px){{.tl-v li{{grid-template-columns:130px 1fr;gap:14px}}}}
@media (max-width:560px){{.tl li{{grid-template-columns:1fr;gap:4px}}}}
.kv{{display:grid;grid-template-columns:200px 1fr;gap:8px 18px;margin:16px 0}}
.kv dt{{font-weight:700}} .kv dd{{margin:0}}
.lang{{display:inline-flex;border:1px solid var(--gold-l);border-radius:999px;background:#fff;padding:3px;gap:2px;flex-shrink:0}}
.lang a{{font-weight:700;font-size:.82rem;letter-spacing:.04em;color:var(--forest-d);text-decoration:none;padding:5px 10px;border-radius:999px}}
.lang a[aria-current]{{background:var(--forest);color:#fff}}
.menu a{{padding:8px 9px}}
@media (max-width:920px){{.lang{{margin-left:auto;order:2}}.burger{{order:3}}}}
@media (max-width:560px){{.kv{{grid-template-columns:1fr}}}}
</style>
{ld}</head>
<body{(' class="'+body_class+'"') if body_class else ''}>
<a class="skip" href="#contenu">Skip to content</a>
<header class="top" id="top">
 <div class="wrap">
  <a class="brand" href="index.html" aria-label="Hormones Zen, home"><img src="{A}img/hormoneszen-entete.webp" alt="Hormones Zen" width="198" height="60"></a>
  <button class="burger" aria-expanded="false" aria-controls="menu" onclick="var t=document.getElementById('top');var o=t.classList.toggle('nav-open');this.setAttribute('aria-expanded',o)"><span></span>Menu</button>
  <nav class="menu" id="menu" aria-label="Main navigation">{nav}<a class="cta" href="contact.html">Contact</a></nav>
  <div class="lang" role="group" aria-label="Langue / Language"><a href="../{fname}" lang="fr" hreflang="fr">FR</a><a href="{fname}" aria-current="true" lang="en">EN</a></div>
 </div>
</header>
<main id="contenu">
{body}
</main>
<footer>
 <div class="wrap">
  <div class="foot">
   <div>
    <img class="fb" src="{A}img/hormoneszen-logo-pied.webp" alt="Hormones Zen" width="260" height="77">
    <p>A non-profit association (French law of 1901) for education and prevention in women’s hormonal health, from adolescence to menopause. All our activities are free.</p>
   </div>
   <div><h4>The association</h4><ul><li><a href="association.html">About us</a></li><li><a href="ateliers.html">Workshops and events</a></li><li><a href="ateliers.html#lives">Free webinars</a></li><li><a href="nyango.html">Nyango, in Africa</a></li><li><a href="soutenir.html">Join, donate</a></li><li><a href="menopause.html">Menopause: campaign and sources</a></li></ul></div>
   <div><h4>Organisations</h4><ul><li><a href="partenaires.html">Become a partner</a></li><li><a href="partenaires.html#presse">Press</a></li><li><a href="contact.html">Host a workshop</a></li></ul></div>
   <div><h4>Follow us</h4><ul><li><a href="https://www.instagram.com/hormoneszen" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/profile.php?id=61575293000595" target="_blank" rel="noopener">Facebook</a></li><li><a href="https://www.tiktok.com/@hormoneszen" target="_blank" rel="noopener">TikTok</a></li><li><a href="https://www.youtube.com/@HormoneZen" target="_blank" rel="noopener">YouTube</a></li></ul></div>
  </div>
  <div class="legal"><span>© 2026 Association Hormones Zen · {SIEGE}</span><span><a href="mentions-legales.html">Legal notice</a> · <a href="confidentialite.html">Privacy</a></span></div>
  <p style="font-size:.82rem;margin-top:14px;opacity:.8">The association’s activities are educational and preventive. They are not a substitute for medical advice.</p>
 </div>
</footer>
<script src="{A}anim.js?v=1" defer></script>
</body>
</html>
'''
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(html)


def band(t, p, btn):
    return f'<section><div class="wrap"><div class="band"><div><h2>{t}</h2><p>{p}</p></div>{btn}</div></div></section>'


# ---------------- Home
page('index.html', 'Hormones Zen · Women’s hormonal health association, Paris',
     'Hormones Zen, a French non-profit association: free webinars, workshops and talks on women’s hormonal health, from adolescence to menopause, with town halls and associations.',
     f'''<section class="hero"><div class="wrap">
 <div>
  <span class="eyebrow">Non-profit association · free activities</span>
  <h1>Understanding your body, at every stage of life</h1>
  <p class="lead">Hormones Zen provides free information on women’s hormonal health at every age: online webinars, workshops, talks and women’s circles, with town halls, community centres and associations.</p>
  <div class="btns"><a class="btn btn-p" href="ateliers.html#lives">Free webinars</a><a class="btn btn-o" href="ateliers.html">Our workshops</a></div>
 </div>
 <figure class="photo"><img src="{A}img/ph-amies-foret.webp" alt="Three smiling friends celebrating in a lush green garden" width="1200" height="953" style="aspect-ratio:5/4;object-position:50% 25%"></figure>
</div></section>

<section class="mist"><div class="wrap"><div class="card"><span class="tag">January 2027</span><h3>A national campaign on menopause</h3><p>In January, Santé publique France launches an information campaign. We will share its messages, and we already list the public sources to stay well informed.</p><a class="more" href="menopause.html">The campaign and our sources →</a></div></div></section>


<section><div class="wrap">
 <div class="sec-head"><span class="eyebrow">Our mission</span><h2>That every woman knows what is happening in her body, and when to see a doctor</h2>
 <p>Painful periods, fertility, pregnancy, perimenopause: hormonal health concerns all women, at every age. Yet prevention information remains scarce and often poorly suited. Hormones Zen wants to change that, with simple, warm and non-judgemental gatherings.</p></div>
 <div class="grid g4">
  <div class="card"><h3>Free webinars</h3><p>Every Thursday evening, January to March 2027: one live hour to understand perimenopause and ask your questions (in French).</p><a class="more" href="ateliers.html#lives">The programme →</a></div>
  <div class="card"><h3>Group workshops</h3><p>Nutrition, cycles, menopause: practical topics, explained simply, with tastings and habits to take home.</p><a class="more" href="ateliers.html">See the workshops →</a></div>
  <div class="card"><h3>Prevention talks</h3><p>For a wide audience, in a town hall, a community hub, a library or at an event: understanding, debunking myths, knowing when to see a doctor.</p><a class="more" href="ateliers.html#formats">The formats →</a></div>
  <div class="card"><h3>Women’s circles</h3><p>Safe spaces where every woman can speak without being judged, share her experience and leave feeling less alone.</p><a class="more" href="ateliers.html#agenda">Events →</a></div>
 </div>
</div></section>

<section class="alt"><div class="wrap split">
 <div>
  <span class="eyebrow">Who we work with</span><h2>All women, from young girls to women after menopause</h2>
  <p>Our activities are for teenage girls, women of childbearing age, mothers-to-be and new mothers, and women in perimenopause and menopause.</p>
  <ul class="checks"><li>Clear language, no jargon</li><li>Guidance on when to see a doctor or a midwife</li><li>Natural approaches presented with discernment</li><li>Rooted in each woman’s culture and cooking</li></ul>
 </div>
 <figure class="portrait"><img src="{A}img/angelique-epee-conference.webp" alt="Angélique Epee giving a prevention talk on women’s hormonal health" width="960" height="1200" loading="lazy" style="aspect-ratio:4/5;object-position:50% 20%"><figcaption>Angélique Epee<span>Prevention talk</span></figcaption></figure>
</div></section>

<section><div class="wrap split">
 <div>
  <span class="eyebrow">Humanitarian project · Africa</span><h2>Nyango, an app that speaks to mothers-to-be</h2>
  <p>88 free audio answers to support pregnancy in villages of French-speaking Africa, even for women who cannot read and have no internet. The association distributes it in Africa only, to the women who need it most.</p>
  <div class="btns"><a class="btn btn-p" href="nyango.html">Discover Nyango</a></div>
 </div>
 <figure class="portrait" style="max-width:260px"><img src="{A}img/ny1.webp" alt="Home screen of the Nyango app" width="390" height="780" style="aspect-ratio:390/780"><figcaption>Nyango<span>88 audio answers</span></figcaption></figure>
</div></section>

<section><div class="wrap">
 <div class="sec-head center"><span class="eyebrow">Act together</span><h2>Three ways to join us</h2></div>
 <div class="grid g3">
  <div class="card"><h3>You are a town hall or an organisation</h3><p>Host a free workshop or talk in your town, your community centre or your association.</p><a class="more" href="partenaires.html">Become a partner →</a></div>
  <div class="card"><h3>You would like to take part</h3><p>Find the upcoming dates and be told about new workshops near you.</p><a class="more" href="ateliers.html#agenda">See the events →</a></div>
  <div class="card"><h3>You would like to support us</h3><p>Join the association or make a donation: every contribution helps us open new free workshops.</p><a class="more" href="soutenir.html">Support us →</a></div>
 </div>
</div></section>
''' + band('Host a workshop in your town', 'Write to us with your organisation, your audience and your availability. We will design the format with you.', f'<a class="btn btn-g" href="mailto:{MAIL_AT}?subject=Hosting%20a%20workshop">{ICO["mail"]}{MAIL_AT}</a>'))

# ---------------- About us
page('association.html', 'About us · Hormones Zen',
     'Hormones Zen, a French non-profit association founded by Angélique Epee, naturopath: purpose, values and organisation.',
     f'''<section class="p-hero"><div class="wrap ph-split"><div>
 <span class="eyebrow">About us</span><h1>An association for education in women’s hormonal health</h1>
 <p class="lead">Hormones Zen is a non-profit association under the French law of 1901, based in Paris. It works exclusively in the fields of health education and the public interest.</p>
</div>
 <figure class="photo"><img src="{A}img/ph-mere-fille.webp" alt="Mother hugging her daughter and kissing her forehead" width="900" height="901" style="aspect-ratio:1/1;object-position:50% 25%"></figure>
</div></section>
<section><div class="wrap narrow">
 <div>
  <h2>Our purpose</h2>
  <ul class="checks">
   <li>Prevention and education in women’s hormonal health, at every stage of life</li>
   <li>Organising group workshops, talks, seminars and women’s circles: hormonal imbalances, fertility, motherhood, menopause</li>
   <li>Promoting naturopathic approaches, herbal medicine and traditional African medicine applied to women’s health</li>
   <li>Sharing scientific and practical information with the general public</li>
   <li>Partnerships with health professionals, community associations and public institutions</li>
   <li>Publishing educational materials: guides, books, digital content</li>
  </ul>
  <p class="notice">The association does not provide any individual medical consultation or any care service.</p>
 </div>
</div></section>
<section class="alt"><div class="wrap split">
 <div>
 <span class="eyebrow">The founder</span><h2>Angélique Epee, naturopath</h2>
 <p>Angélique Epee is a naturopath specialising in women’s hormonal health. In her practice, she brings together modern naturopathy, traditional Chinese medicine and ancestral African knowledge.</p>
 <p>A certified naturopath, she went on to spend time in India, in Ayurvedic centres, and in China, with a specialist in traditional Chinese medicine who has more than twenty years of experience. Spiritual retreats in Costa Rica, Peru and above all Cameroon deepened her knowledge of traditional healing practices.</p>
 <p>She is the author of the Hormones Zen collection, four books for each season of a woman’s life: <i>Adolescence &amp; Hormones</i>, <i>La Femme que je suis</i>, <i>Les Saisons d’une Maman</i> and <i>Ménopause &amp; Renaissance</i> (in French). Her consultations, workplace sessions, books and the Mafo app are run by her company, <a href="https://mussima.fr" target="_blank" rel="noopener">Mussima</a>, which focuses on perimenopause and menopause. The association runs all the free activities: webinars, workshops in town halls and associations, and the Nyango app in Africa.</p>
 <a href="https://mussima.fr/en/" target="_blank" rel="noopener" style="display:inline-block;margin-top:6px"><img src="{A}img/mussima-logo-2026.webp" alt="Mussima logo" width="200" height="105" style="width:200px;height:auto;background:#fff;border-radius:14px;padding:8px"></a>
 </div>
 <figure class="portrait"><img src="{A}img/angelique-epee.webp" alt="Angélique Epee, naturopath, founder and president of the Hormones Zen association" width="1254" height="1254" loading="lazy"><figcaption>Angélique Epee<span>Founder and president</span></figcaption></figure>
</div></section>
<section><div class="wrap narrow">
 <span class="eyebrow">Our values</span><h2>What guides our work</h2>
 <div class="grid g3" style="margin-top:20px">
  <div class="card"><h3>Understand before acting</h3><p>Explaining the body without jargon, so that every woman can make her own choices.</p></div>
  <div class="card"><h3>A bridge to care</h3><p>Natural approaches with discernment, always alongside medical follow-up.</p></div>
  <div class="card"><h3>No judgement</h3><p>Every woman speaks freely, from the shyest to the most talkative.</p></div>
 </div>
 <h2 style="margin-top:40px">The association at a glance</h2>
 <dl class="kv"><dt>Legal form</dt><dd>Non-profit association (French law of 1901)</dd><dt>Registered office</dt><dd>{SIEGE}</dd><dt>RNA number</dt><dd>{RNA}</dd><dt>President</dt><dd>Angélique Epee</dd><dt>Contact</dt><dd>{mail()}</dd></dl>
</div></section>
''' + band('Join the association', 'Becoming a member supports prevention, and you are the first to hear about our workshops.', '<a class="btn btn-g" href="soutenir.html">Join or donate</a>'))

# ---------------- Workshops
page('ateliers.html', 'Workshops, talks and events · Hormones Zen',
     'Free workshops, talks, webinars and women’s circles of the Hormones Zen association: upcoming dates and topics for town halls, community centres and associations.',
     f'''<section class="p-hero"><div class="wrap narrow">
 <span class="eyebrow">Workshops, talks and events · all free</span><h1>Learning together, in good spirits</h1>
 <p class="lead">Webinars, workshops, talks and women’s circles, for everyone from young girls to women after menopause. More than a lecture, a time for sharing, where everyone leaves with practical tips. From January to March 2027, a webinar every Thursday (in French); from February to June, one workshop a month.</p>
 <div class="btns" style="justify-content:center"><a class="btn btn-p" href="#agenda">Upcoming dates</a><a class="btn btn-o" href="#formats">Host a workshop</a></div>
</div></section>
<div id="agenda"></div>
<section class="mist" id="lives"><div class="wrap">
 <div class="sec-head"><span class="eyebrow">Free webinars · January to March</span><h2>Perimenopause, every Thursday at 8.30 pm</h2></div>
 <div class="event" style="grid-template-columns:1fr">
 <div>
 <p class="lead">From January to March 2027, a free webinar every Thursday to understand perimenopause and menopause, ask your questions live and leave with practical guidance. Live with Angélique Epee, naturopath. The webinars are in French.</p>
 <ul class="event-meta">
   <li><b>Thursday 7 January</b> · Am I in perimenopause? The first signs</li>
   <li><b>Thursday 14 January</b> · Exhaustion, the symptom nobody talks about</li>
   <li><b>Thursday 21 January</b> · Sleep and waking up at 3 am</li>
   <li><b>Thursday 28 January</b> · Brain fog</li>
   <li><b>Thursday 4 February</b> · Mood, anxiety and anger</li>
   <li><b>Thursday 11 February</b> · Intimacy and libido</li>
   <li><b>Thursday 18 February</b> · Weight gain and metabolism</li>
   <li><b>Thursday 25 February</b> · Muscle, bones and strength</li>
   <li><b>Thursday 4 March</b> · Menopausal hormone therapy: how to talk about it with your doctor</li>
   <li><b>Thursday 11 March</b> · Plants and supplements: what we know, and the precautions</li>
 </ul>
 <p class="muted" style="margin:10px 0 0">A French national campaign on menopause is announced for January 2027. <a href="menopause.html" target="_blank" rel="noopener">The campaign and our official sources</a></p>
 <p class="muted" style="margin:10px 0 0">Paris time (8.30 pm in Douala and Yaoundé, 7.30 pm in Abidjan and Dakar).</p>
 <div class="btns"><a class="btn btn-p" href="../telechargements/lives-jeudi-2027.ics" download>Add the 10 webinars to my calendar</a><a class="btn btn-o" href="https://mussima.fr/mafo/app/index-en.html#communaute">Sign up in the Mafo app</a></div>
 </div>
 </div>
</div></section>
<section id="soupe-joumou"><div class="wrap split">
 <div>
  <span class="eyebrow">Next workshop · Sunday 24 January 2027</span><h2>Soup joumou: cooking freedom, playing history</h2>
  <p>Hormones Zen joins the association <b>Kafe Kiltirel</b> for a day around soup joumou, the Haitian dish of freedom, on UNESCO’s heritage list since 2021. In the morning, we cook it together (vegetarian workshop) and share the meal; in the afternoon, we replay in three acts the Revolution that led to Haiti’s independence on 1 January 1804.</p>
  <p><b>Angélique’s talk, as a naturopath: “The benefits of Haitian and African spices, between health, traditions and ancestral heritage”.</b> Cloves, thyme, garlic, chilli, ginger… the spices that flavour soup joumou and our kitchens also have a history of care. Their traditional uses for digestion, vitality and well-being, how to bring them into everyday life, and what the knowledge passed down by our elders still teaches us today.</p>
  <ul class="event-meta">
   <li><b>When</b> · Sunday 24 January 2027, 10 am – 4.45 pm</li>
   <li><b>Where</b> · Centre Rosa Parks, Paris 19th</li>
   <li><b>With</b> · Christie Baz, cultural mediator and author, and the storyteller Félicien</li>
   <li><b>Who</b> · 10 to 40 people, games and activities for children (in French)</li>
  </ul>
  <div class="btns"><a class="btn btn-p" href="mailto:contact.kafekiltirel@gmail.com?subject=Soup%20joumou%2024%20January%20booking">{ICO["mail"]}Book with Kafe Kiltirel</a></div>
 </div>
 <figure class="portrait"><img src="{A}img/atelier-soupe-joumou-2027.webp" alt="Poster for the soup joumou day with Kafe Kiltirel and Hormones Zen, 24 January 2027 at Centre Rosa Parks, Paris 19th" width="900" height="1272" loading="lazy" style="aspect-ratio:900/1272"></figure>
</div></section>
<section class="alt" id="mensuels"><div class="wrap narrow">
 <span class="eyebrow">Monthly workshops · February to June 2027</span><h2>One workshop a month, five topics</h2>
 <p>Five topics, five gatherings. Dates and venues are being scheduled with our partner organisations and will be announced here.</p>
 <ul class="tl tl-v">
  <li><a class="tl-pic" href="../assets/img/atelier-2027-fevrier.webp" target="_blank" rel="noopener"><img src="../assets/img/atelier-2027-fevrier.webp" alt="Workshop poster : Stress, cortisol and hormones: getting out of survival mode." width="900" height="985" loading="lazy"></a><div><span class="d">February 2027</span><b>Stress, cortisol and hormones: getting out of survival mode.</b> Understanding what stress and mental load do to your hormones, and finding simple ways to breathe again. For all women aged 18 to 60.</div></li>
  <li><a class="tl-pic" href="../assets/img/atelier-2027-mars.webp?v=2" target="_blank" rel="noopener"><img src="../assets/img/atelier-2027-mars.webp?v=2" alt="Workshop poster : Plants, spices and natural remedies: nature’s pharmacy for your hormones." width="900" height="985" loading="lazy"></a><div><span class="d">March 2027</span><b>Plants, spices and natural remedies: nature’s pharmacy for your hormones.</b> Herbal teas, kitchen spices, plants for the cycle and for menopause: what they are for, how to use them safely and when to seek medical advice. With a tasting of herbal teas and spices. For all women aged 18 to 65.</div></li>
  <li><a class="tl-pic" href="../assets/img/atelier-2027-avril.webp" target="_blank" rel="noopener"><img src="../assets/img/atelier-2027-avril.webp" alt="Workshop poster : Painful periods, heavy periods and PMS: when everything intensifies in perimenopause." width="900" height="985" loading="lazy"></a><div><span class="d">April 2027</span><b>Painful periods, heavy periods and PMS: when everything intensifies in perimenopause.</b> As they approach their forties, many women find their pain, bleeding and premenstrual symptoms getting worse. Understanding why, recognising the signs that call for a doctor’s visit (fibroids, iron deficiency, endometriosis) and leaving with practical solutions for everyday life. For women aged 35 to 55.</div></li>
  <li><a class="tl-pic" href="../assets/img/atelier-2027-mai.webp" target="_blank" rel="noopener"><img src="../assets/img/atelier-2027-mai.webp" alt="Workshop poster : Exhausted mothers: mental load, sleep and postpartum." width="900" height="985" loading="lazy"></a><div><span class="d">May 2027</span><b>Exhausted mothers: mental load, sleep and postpartum.</b> A time for mums, as Mother’s Day approaches, to put the burden down and leave with resources.</div></li>
  <li><a class="tl-pic" href="../assets/img/atelier-2027-juin.webp" target="_blank" rel="noopener"><img src="../assets/img/atelier-2027-juin.webp" alt="Workshop poster : Eating well during perimenopause: the plate that supports the transition." width="900" height="985" loading="lazy"></a><div><span class="d">June 2027</span><b>Eating well during perimenopause: the plate that supports the transition.</b> What changes in the body after 40 (blood sugar, belly, bones, sleep) and the dietary adjustments that really help: protein, fibre, healthy fats, calcium, regular meals. With tastings and recipes inspired by African cuisines.</div></li>
 </ul>
 <p class="mini">Our workshops are times for information and discussion. They are not a substitute for medical advice.</p>
 <div class="card" style="margin-top:24px"><h3>Hear about the dates</h3><p>To know as soon as one of these workshops is scheduled near you, write to us or follow <b>@hormoneszen</b> on Instagram and Facebook.</p><div class="btns"><a class="btn btn-p" href="mailto:{MAIL}?subject=Tell%20me%20about%20upcoming%20workshops">{ICO["mail"]}Keep me posted</a><a class="btn btn-o" href="https://wa.me/{WA}" target="_blank" rel="noopener">{ICO["wa"]}WhatsApp</a></div></div>
 </div></section>
<section><div class="wrap split">
 <div>
  <span class="eyebrow">Our latest workshop</span><h2>Menopause &amp; Renaissance at MINA</h2>
  <p>On 5 December 2026, the association led a workshop-talk at MINA, the African designers’ market in Paris. Around ten women and nearly an hour and a half of discussion: understanding the hormonal transition, recognising the changes, leaving with practical guidance.</p>
  <p>No lecture, but a time of sharing where everyone spoke, from the shyest to the most talkative. This is the method we offer to town halls and organisations.</p>
  <div class="btns"><a class="btn btn-p" href="mailto:{MAIL_AT}?subject=Hosting%20a%20workshop">{ICO["mail"]}Host this workshop</a></div>
 </div>
 <figure class="portrait"><img src="{A}img/atelier-mina-2026.webp" alt="Poster for the Menopause and Renaissance workshop-talk at MINA, 5 December 2026" width="800" height="875"><figcaption>Menopause &amp; Renaissance<span>MINA, Paris, 5 December 2026</span></figcaption></figure>
</div></section>
<section class="alt" id="themes"><div class="wrap">
 <div class="sec-head"><span class="eyebrow">On request</span><h2>Our workshops and talks</h2><p class="lead">Topics we run for your audience, on the date that suits you.</p></div>
 <figure class="photo"><img src="{A}img/ph-atelier-salle.webp" alt="Attentive participants seated around tables in a bright room" width="1600" height="800" loading="lazy" style="aspect-ratio:2/1;object-position:50% 60%;margin-bottom:34px"></figure>
 <div class="grid g2">
  <div class="card"><span class="tag">Nutrition · all ages</span><h3>Your body changes, so should your plate</h3><p><b>Eating right, from adolescence to menopause.</b> What the body needs at every age, explained simply, with tastings of juices, fruit and vegetables during the talk.</p><p class="mini">About 1 hour · up to 30 people</p></div>
  <div class="card"><span class="tag">Menopause</span><h3>Menopause &amp; Renaissance</h3><p><b>What if menopause were your best new beginning?</b> Understanding the hormonal transition, recognising the changes, finding practical guidance (nutrition, physical activity, sleep), knowing when to see a doctor, and making this passage a new chapter.</p><p class="mini">30 minutes to 1 h 30 with discussion · open to all</p></div>
 </div>
 <figure style="margin:34px auto 0;max-width:560px"><img src="{A}img/angelique-epee-conference.webp" alt="Angélique Epee giving a talk on women’s hormonal health" width="960" height="1200" loading="lazy" style="width:100%;aspect-ratio:4/3;object-fit:cover;object-position:50% 20%;border-radius:22px;box-shadow:var(--shadow)"></figure>
 <p class="center" style="margin-top:24px">Other topics can be tailored to your audience: cycles and premenstrual syndrome, adolescence, pregnancy and postpartum, stress and sleep.</p>
</div></section>
<section id="formats"><div class="wrap split">
 <div>
  <span class="eyebrow">How it works</span><h2>A proven method</h2>
  <ol class="steps">
   <li><b>Beforehand</b>, we design the format with you: audience, length, venue, group size, topic.</li>
   <li><b>We reach out to the participants</b> before the workshop, so that everyone feels welcome.</li>
   <li><b>During the workshop</b>, no reading from slides: clear explanations, shared experiences, recipes and tips flowing both ways.</li>
   <li><b>Everyone gets to speak</b>, from the shyest to the most talkative, without judgement.</li>
   <li><b>At the end</b>, every participant leaves with practical guidance and free resources.</li>
  </ol>
 </div>
 <div class="card">
  <h3>For organisers</h3>
  <ul class="checks"><li>Town halls, community centres, associations’ hubs</li><li>Libraries, health centres, mother and child health centres</li><li>Women’s and community associations</li><li>Events, fairs, designers’ markets</li></ul>
  <p class="mini">Our sessions are free for town halls, community hubs and associations. Companies: workshops and talks are offered by <a href="https://mussima.fr/en/accompagnements.html#entreprise" target="_blank" rel="noopener">Mussima</a>.</p>
  <a class="btn btn-p" href="mailto:{MAIL_AT}?subject=Hosting%20a%20workshop">{ICO["mail"]}Host a workshop</a>
 </div>
</div></section>
<section class="alt"><div class="wrap narrow">
 <span class="eyebrow">Free resources</span><h2>To go further after the workshop</h2>
 <p>Participants leave with free resources created by Angélique Epee: the cards and audio series in the <a href="https://mussima.fr/mafo.html" target="_blank" rel="noopener">Mafo</a> app for perimenopause and menopause, the <a href="nyango.html">Nyango</a> audio app for pregnancy, and the HormonesZen podcast on <a href="https://open.spotify.com/show/4NzC1UsA0jLHVyaeM6UFED" target="_blank" rel="noopener">Spotify</a> (all in French for now).</p>
 <p>Our events inform and guide. They do not replace a consultation with a doctor, gynaecologist or midwife. For official information (in French): <a href="https://www.sante.fr/menopause-perimenopause" target="_blank" rel="noopener">the Santé.fr menopause pages</a>. In France, between ages 45 and 50, the national health insurance also offers “Mon bilan prévention”. <a href="menopause.html">The 2027 campaign and all our sources</a>.</p>
</div></section>
''' + band('A workshop for your audience?', 'Tell us who you welcome and when: we will reply with a proposal.', f'<a class="btn btn-g" href="mailto:{MAIL_AT}?subject=Hosting%20a%20workshop">{ICO["mail"]}Write to us</a>'))

# ---------------- Menopause 2027
page('menopause.html', 'Menopause: the 2027 national campaign and our sources · Hormones Zen',
     'The French national menopause campaign announced for January 2027, and the public sources to find information: Santé.fr, ameli.fr, Ministry of Health.',
     f'''<section class="p-hero"><div class="wrap ph-split"><div>
 <span class="eyebrow">Menopause · January 2027</span><h1>2027: menopause is finally being talked about</h1>
 <p class="lead">In January 2027, Santé publique France, the national public health agency, launches an information campaign on menopause. Hormones Zen welcomes it and will share its messages in its workshops and online events.</p>
 <div class="btns"><a class="btn btn-p" href="https://sante.gouv.fr/prevention-en-sante/sante-des-populations/sante-des-femmes/article/la-menopause-s-informer-et-en-parler" target="_blank" rel="noopener">The Ministry’s announcement (in French)</a><a class="btn btn-o" href="ateliers.html">Our workshops</a></div>
</div>
 <figure class="photo"><img src="{A}img/ph-rire-foulard.webp" alt="Woman laughing heartily, a colourful shawl over her hair" width="900" height="769" style="aspect-ratio:1/1;object-position:50% 40%"></figure>
</div></section>
<section><div class="wrap split">
 <div><span class="eyebrow">Our role</span><h2>Bringing this information closer to you</h2>
 <p>Menopause is a natural stage of life. We help each woman understand it, talk about it without taboo and know when to see a doctor, in a place where she can ask questions without being judged.</p>
 <p>As soon as the campaign videos are online, the links will be added here.</p></div>
 <div class="card"><h3>Key points</h3><ul class="checks"><li>Perimenopause starts around age 47 on average, menopause around 51</li><li>Menopause is confirmed after 12 months without periods</li><li>Varied diet, movement, sleep: healthy habits matter</li><li>Treatments exist: talk to a doctor, gynaecologist or midwife</li><li>Plants and supplements: always ask a health professional first</li></ul></div>
</div></section>
<section class="alt" id="sources"><div class="wrap narrow">
 <span class="eyebrow">Our sources</span><h2>Where to find reliable information</h2>
 <p>Our menopause content is based on the following public information, in French.</p>
 <ul class="checks"><li><b>Santé.fr</b> : <a href="https://www.sante.fr/menopause-perimenopause" target="_blank" rel="noopener">menopause and perimenopause pages</a></li><li><b>Santé.fr</b> : <a href="https://www.sante.fr/menopause-perimenopause/symptomes-menopause" target="_blank" rel="noopener">symptoms</a></li><li><b>Santé.fr</b> : <a href="https://www.sante.fr/menopause-perimenopause/vivre-au-mieux-menopause" target="_blank" rel="noopener">living well with menopause (healthy habits, plants and supplements)</a></li><li><b>Santé.fr</b> : <a href="https://www.sante.fr/menopause-perimenopause/traitements-pour-menopause" target="_blank" rel="noopener">treatments</a></li><li><b>Ameli.fr</b> : <a href="https://www.ameli.fr/assure/sante/themes/menopause" target="_blank" rel="noopener">the national health insurance menopause pages</a></li><li><b>Ameli.fr</b> : <a href="https://www.ameli.fr/assure/sante/themes/menopause/perimenopause-premenopause-symptomes-et-contraception" target="_blank" rel="noopener">perimenopause and contraception</a></li><li><b>Ameli.fr</b> : <a href="https://www.ameli.fr/assure/sante/themes/menopause/traitement" target="_blank" rel="noopener">lifestyle and treatment</a></li><li><b>Ameli.fr</b> : <a href="https://www.ameli.fr/assure/sante/themes/menopause/le-sommeil-la-menopause" target="_blank" rel="noopener">sleep and menopause</a></li><li><b>Mon bilan prévention</b> : <a href="https://www.sante.fr/mon-bilan-prevention" target="_blank" rel="noopener">a fully covered check-up, including between ages 45 and 50</a></li><li><b>Ministère de la Santé</b> : <a href="https://sante.gouv.fr/prevention-en-sante/sante-des-populations/sante-des-femmes/article/la-menopause-s-informer-et-en-parler" target="_blank" rel="noopener">the national menopause conference and the measures announced</a></li><li><b>Anses</b> : <a href="https://www.anses.fr/fr/system/files/NUT-Sy-phytoestrogenes.pdf" target="_blank" rel="noopener">phytoestrogens (summary, PDF)</a></li></ul>
 <div class="card" style="margin:18px 0 20px"><h3>The official guide to talking about menopause</h3><p>Published by the French health directorate (Direction générale de la Santé) for content creators: definitions, symptoms, words to prefer and signs that call for medical advice.</p><div class="btns"><a class="btn btn-p" href="https://sante.gouv.fr/sites/sante-gouv/files/2026-12/guide_de_bonnes_pratiques_pour_parler_de_menopause.pdf" target="_blank" rel="noopener">Read the guide (PDF, in French)</a></div></div>
 <p class="mini">Hormones Zen is an independent association. It is neither a partner of these organisations nor appointed by them. List compiled in December 2026.</p>
</div></section>
''')

# ---------------- Events
# ---------------- Nyango
NY = f'''<section class="p-hero"><div class="wrap">
 <div class="logo-box"><img src="{A}img/nyango-logo.webp" alt="Nyango logo: pregnant woman wearing a turban, orange tones" width="420" height="840"></div>
 <div><span class="tag ny">Pregnancy app · free</span><h1>Nyango, my pregnancy in questions</h1>
 <p class="lead">An app that speaks. 88 audio answers, written by Angélique Epee, to support mothers-to-be during pregnancy and the baby’s first days. Even without being able to read. Even without internet. Distributed in Africa only.</p>
 <p style="font-weight:700;margin:0 0 18px"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" style="vertical-align:-3px;margin-right:6px"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18" fill="none" stroke="currentColor" stroke-width="2"/></svg>In French and English, spoken and written. Written versions in 7 other languages in preparation.</p>
 <div class="btns"><a class="btn btn-ny" href="https://mussima.fr/telechargements/Nyango.apk" download>{ICO["android"]}Download for Android</a><a class="btn btn-ny-o" href="https://mussima.fr/nyango/app/" target="_blank" rel="noopener">{ICO["play"]}Try it online</a></div></div>
</div></section>

<section class="alt"><div class="wrap split">
 <div><span class="eyebrow" style="color:var(--ny)">Who it is for</span><h2>For the women information does not reach</h2>
 <p>In many villages of French-speaking Africa, mothers-to-be live far from a health centre, read little and are often very young. Nyango brings them the right information, in a reassuring voice, on the phone they already have.</p>
 <ul class="checks"><li><b>88 short audio answers</b>, in French and English, with simple words</li><li><b>Danger signs</b> at the top of the app: when to go to the health centre straight away</li><li><b>An illustrated calendar</b>, month by month, with what to do</li><li><b>Works without internet</b> once installed</li><li><b>Shared via WhatsApp</b>, from one woman to the next</li></ul></div>
 <div class="phones"><div class="phone"><img src="{A}img/ny1.webp" alt="Nyango home screen: listen to the introduction and danger signs" width="390" height="780" loading="lazy"></div><div class="phone"><img src="{A}img/ny2.webp" alt="Nyango pregnancy calendar, month 1" width="390" height="780" loading="lazy"></div></div>
</div></section>

<section><div class="wrap narrow center">
 <span class="eyebrow" style="color:var(--ny)">Our commitment</span><h2>A bridge to care, never a substitute</h2>
 <p class="lead">Nyango does not replace the midwife, the nurse or the doctor. It helps women ask the right questions, recognise warning signs and go to the health centre at the right time.</p>
</div></section>

<section class="alt" id="telecharger"><div class="wrap split">
 <div><span class="eyebrow" style="color:var(--ny)">Get Nyango</span><h2>Three ways to have it on your phone</h2><p>Need help? <a href="https://mussima.fr/installer-nyango.html" target="_blank" rel="noopener"><b>The step-by-step installation guide, Android and iPhone</b></a> (in French), to share via WhatsApp.</p>
 <div class="dl">
  <div class="dl-item"><div class="ico">{ICO["android"]}</div><div><h3>The Android app</h3><p>For Android phones. A Nyango icon on the home screen, and everything works without internet. About 30 MB.</p><a class="btn btn-ny" href="https://mussima.fr/telechargements/Nyango.apk" download>{ICO["android"]}Download the APK</a></div></div>
  <div class="dl-item"><div class="ico">{ICO["wa2"]}</div><div><h3>The file to share via WhatsApp</h3><p>For all phones, even without installing anything. Send it as a “Document” and open it in the browser. About 20 MB.</p><a class="btn btn-ny-o" href="https://mussima.fr/telechargements/Nyango.html" download>{ICO["wa2"]}Download the file</a></div></div>
  <div class="dl-item"><div class="ico">{ICO["globe"]}</div><div><h3>Online</h3><p>To try the app straight away, with an internet connection.</p><a class="btn btn-ny-o" href="https://mussima.fr/nyango/app/" target="_blank" rel="noopener">{ICO["play"]}Open Nyango</a></div></div>
 </div></div>
 <div><h3>Installing the Android app</h3><ol class="steps"><li>Download the file, or receive it via WhatsApp as a “Document”.</li><li>Tap the file, then <b>Install</b>.</li><li>If the phone blocks it, tap <b>Settings</b> and allow this source, then go back and tap <b>Install</b>.</li><li>The Nyango icon appears on the home screen.</li></ol>
 <h3 style="margin-top:26px">Installing Nyango on iPhone</h3><ol class="steps"><li>Open <b>mussima.fr/nyango/app</b> in <b>Safari</b>, or tap “Open Nyango” on this page.</li><li>Tap the <b>Share</b> button, the square with an upward arrow, at the bottom of the screen.</li><li>Scroll down and tap <b>Add to Home Screen</b>, then <b>Add</b>.</li><li>Open Nyango once with an internet connection. It then works without a network, and each audio stays available offline after the first listen.</li></ol><p class="mini">The APK file does not work on iPhone.</p>
 <p class="notice" style="margin-top:18px">Nyango requires no account, collects no data and contains no advertising. <a href="https://mussima.fr/confidentialite.html" target="_blank" rel="noopener">Learn more</a> (in French)</p></div>
</div></section>

'''
page('nyango.html', 'Nyango, my pregnancy in questions · Hormones Zen',
     'Nyango: 88 free audio answers for mothers-to-be in rural areas of French-speaking Africa, without internet and shareable via WhatsApp. Download the Android app, the WhatsApp file or open it online.',
     NY + f"""
<section><div class="wrap narrow">
 <span class="eyebrow" style="color:var(--ny)">Humanitarian project</span><h2>First steps in Cameroon</h2>
 <p>Nyango was born from an observation shared by a nurse working in remote rural areas: in many villages there is no pregnancy follow-up at all, and danger signs are not recognised in time. The Hormones Zen association supports its distribution to the women who need it most.</p>
 <ul class="tl">
  <li><span class="d">Dec. 2026</span><div><b>Test phase.</b> The 88 audio answers are ready in French and English, and the app is being tested free of charge.</div></li>
  <li><span class="d">2027</span><div><b>Scaling up.</b> Training local relays (midwives, community workers, women’s associations).</div></li>
 </ul>
</div></section>

<section class="alt" id="agir"><div class="wrap">
 <div class="sec-head center"><span class="eyebrow" style="color:var(--ny)">Act with us</span><h2>Everyone can help Nyango go further</h2></div>
 <div class="grid g3">
  <div class="card"><h3>Become a relay</h3><p>Are you a midwife, a nurse, a community worker or a member of a women’s association, in Africa or in the diaspora? Get the app and pass it on to the mothers-to-be around you.</p><a class="more" href="mailto:{MAIL}?subject=Becoming%20a%20Nyango%20relay">Become a relay →</a></div>
  <div class="card"><h3>Distribute it with your organisation</h3><p>Health centres, NGOs, community health networks, local authorities: let’s include Nyango in your maternal health programmes.</p><a class="more" href="mailto:{MAIL}?subject=Nyango%20partnership">Propose a partnership →</a></div>
  <div class="card"><h3>Fund new content</h3><p>Translations into local languages, new audio answers, training for relays: a donation or sponsorship moves the project forward.</p><a class="more" href="soutenir.html">Support the association →</a></div>
 </div>
 <p class="mini center" style="margin-top:22px">Nyango was created by Angélique Epee and is distributed by the Hormones Zen association, in Africa only.</p>
</div></section>
""" + band('Would you like to help Nyango?', 'Relay, partner or donor: write to us, we reply personally.', f'<a class="btn btn-g" href="mailto:{MAIL}?subject=Nyango">{ICO["mail"]}{MAIL}</a>'), body_class='ny-page')

# ---------------- Partners & press
page('partenaires.html', 'Partners and press · Hormones Zen',
     'Town halls, local authorities, associations and media: working with the Hormones Zen association.',
     f'''<section class="p-hero"><div class="wrap ph-split"><div>
 <span class="eyebrow">Local authorities and partners</span><h1>Let’s work together for women’s health</h1>
 <p class="lead">Hormones Zen works with town halls, community centres, associations and health professionals to bring prevention as close as possible to women.</p>
</div>
 <figure class="photo"><img src="{A}img/ph-jeune-lectrice.webp" alt="Smiling young woman in a headscarf holding an open book" width="900" height="876" style="aspect-ratio:1/1;object-position:50% 20%"></figure>
</div></section>
<section><div class="wrap">
 <div class="grid g3">
  <div class="card"><h3>What we bring</h3><ul class="checks"><li>Ready-to-run workshops, adapted to your audience</li><li>A speaker who is a naturopath and author</li><li>Free resources for participants</li></ul></div>
  <div class="card"><h3>What you bring</h3><ul class="checks"><li>A venue and a time slot</li><li>Outreach to your audiences</li><li>Where possible, support with the organisation</li></ul></div>
  <div class="card"><h3>What we build together</h3><ul class="checks"><li>Long-term workshop series</li><li>Activities on key dates: International Women’s Day, World Menopause Day</li><li>Jointly funded projects</li></ul></div>
 </div>
</div></section>
<section class="alt"><div class="wrap split">
 <div>
  <span class="eyebrow">Documents</span><h2>Information pack for town halls and partners</h2>
  <p>Presentation of the association, workshop catalogue, references and terms: we will send you the full pack on request, with a proposal adapted to your organisation.</p>
  <div class="btns"><a class="btn btn-p" href="mailto:{MAIL_AT}?subject=Partner%20information%20pack%20request">{ICO["mail"]}Get the pack</a></div>
 </div>
 <div class="card">
  <h3>The association at a glance</h3>
  <dl class="kv"><dt>Legal form</dt><dd>Non-profit association (French law of 1901)</dd><dt>Registered office</dt><dd>{SIEGE}</dd><dt>RNA</dt><dd>{RNA}</dd><dt>President</dt><dd>Angélique Epee</dd></dl>
 </div>
</div></section>
<section id="presse"><div class="wrap narrow">
 <span class="eyebrow">Press</span><h2>Journalists and media</h2>
 <p>Angélique Epee speaks about women’s hormonal health, menopause, motherhood and African care traditions. Interviews, columns, profiles, live sessions: write to us.</p>
 <dl class="kv"><dt>Press contact</dt><dd>{mail(MAIL_PR, 'Press enquiry')}</dd><dt>WhatsApp</dt><dd><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{WA_TXT}</a></dd><dt>Books</dt><dd><a href="https://mussima.fr/livres.html" target="_blank" rel="noopener">The Hormones Zen collection</a> (in French)</dd><dt>Podcast</dt><dd><a href="https://open.spotify.com/show/4NzC1UsA0jLHVyaeM6UFED" target="_blank" rel="noopener">HormonesZen on Spotify</a> (in French)</dd></dl>
</div></section>
''')

# ---------------- Support us
page('soutenir.html', 'Join and donate · Hormones Zen',
     'Support the Hormones Zen association: membership and donations on HelloAsso, for prevention workshops accessible to all.',
     f'''<section class="p-hero"><div class="wrap ph-split"><div>
 <span class="eyebrow">Support us</span><h1>Every contribution opens one more workshop</h1>
 <p class="lead">The association relies on memberships, donations and the support of its partners. Payments are made securely on HelloAsso.</p>
</div>
 <figure class="photo"><img src="{A}img/ph-saut-fleurs.webp" alt="Woman jumping for joy above a field of yellow flowers" width="900" height="901" style="aspect-ratio:1/1;object-position:50% 40%"></figure>
</div></section>
<section><div class="wrap">
 <div class="grid g2">
  <div class="card"><h3>Join the association</h3><p>Become a member of Hormones Zen: you support prevention, you are the first to hear about workshops and you can take part in the life of the association.</p><div class="btns">{ha_btn(HA_ADH, 'Join')}</div></div>
  <div class="card"><h3>Make a donation</h3><p>A donation, however small, pays for materials, tastings and free access to the workshops for participants.</p><div class="btns">{ha_btn(HA_DON, 'Donate', 'btn btn-o')}</div></div>
 </div>
 <p style="margin-top:20px">Find the association on <a href="{HA_PAGE}" target="_blank" rel="noopener">its HelloAsso page</a>.</p>
 <p class="notice" style="margin-top:12px">HelloAsso is a solidarity platform: it takes no commission on payments to associations. At checkout, you are offered a voluntary contribution to HelloAsso: it is optional, and you can set it to zero.</p>
</div></section>
''' + band('A company or a foundation?', 'Let’s talk about a partnership or sponsorship to fund a series of workshops.', f'<a class="btn btn-g" href="mailto:{MAIL}?subject=Partnership%20or%20sponsorship">{ICO["mail"]}Write to us</a>'))

# ---------------- Contact
page('contact.html', 'Contact · Hormones Zen',
     'Contact the Hormones Zen association: host a workshop, become a partner, press, membership.',
     f'''<section class="p-hero"><div class="wrap narrow">
 <span class="eyebrow">Contact</span><h1>Write to us</h1>
 <p class="lead">We reply personally, usually within a few days. You can write to us in English or in French.</p>
</div></section>
<section><div class="wrap">
 <div class="grid g3">
  <div class="card"><h3>Host a workshop</h3><p>Town halls, community centres, associations.</p><p>{mail(MAIL_AT, 'Hosting a workshop')}</p></div>
  <div class="card"><h3>Press and media</h3><p>Interviews, columns, profiles.</p><p>{mail(MAIL_PR, 'Press enquiry')}</p></div>
  <div class="card"><h3>Any other question</h3><p>Membership, taking part, partnerships.</p><p>{mail()}</p></div>
 </div>
 <div class="card" style="margin-top:22px"><h3>By WhatsApp</h3><p>{WA_TXT}</p><a class="btn btn-o" href="https://wa.me/{WA}?text=Hello%2C%20I%20am%20writing%20from%20the%20Hormones%20Zen%20website." target="_blank" rel="noopener">{ICO["wa"]}Message us on WhatsApp</a></div>
 <p class="mini" style="margin-top:18px">Registered office: Association Hormones Zen, {SIEGE}</p>
</div></section>
''')

# ---------------- Legal notice
page('mentions-legales.html', 'Legal notice · Hormones Zen', 'Legal notice of the hormoneszen.com website.',
     f'''<section class="p-hero"><div class="wrap narrow"><h1>Legal notice</h1></div></section>
<section><div class="wrap narrow prose">
 <h2>Website publisher</h2>
 <p>Association Hormones Zen, a non-profit association governed by the French law of 1 July 1901.<br>Registered office: {SIEGE}<br>RNA number: {RNA}<br>Contact: {mail()}</p>
 <h2>Publication director</h2><p>Angélique Epee, president of the association.</p>
 <h2>Hosting</h2><p>GitHub Pages, a service of GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States.</p>
 <h2>Intellectual property</h2><p>The texts, logos and visuals on this website belong to the Hormones Zen association or to their authors. Any reproduction without permission is prohibited.</p>
 <p>Some illustration photos come from Pexels (Anthony Shkraba, Kampus, Musstashy, Gabby K, Leyla Helvaci, Helen1, Bertelli Fotografia) and remain the property of their authors. The people pictured are models: they have no connection with the association.</p>
 <h2>Disclaimer</h2><p>The content of this website and the association’s activities are informative, educational and preventive. They are not a substitute for medical advice.</p>
 <p class="mini">The French version of this notice prevails.</p>
</div></section>''')

# ---------------- Privacy
page('confidentialite.html', 'Privacy · Hormones Zen', 'Privacy policy of the hormoneszen.com website.',
     f'''<section class="p-hero"><div class="wrap narrow"><h1>Privacy</h1></div></section>
<section><div class="wrap narrow prose">
 <h2>What we collect</h2>
 <p>This website sets no cookies and contains no forms. When you write to us by email or WhatsApp, we use your contact details only to reply to you and, if you ask us to, to let you know about upcoming workshops.</p>
 <h2>Memberships and donations</h2>
 <p>Memberships and donations are processed by HelloAsso, which sends us the information needed to manage members and issue receipts. This data is never sold.</p>
 <h2>Your rights</h2>
 <p>You can ask to access, correct or delete your data by writing to {mail()}. You can also contact the CNIL, the French data protection authority (cnil.fr).</p>
 <p class="mini">The French version of this policy prevails.</p>
</div></section>''')

print('ok en')


# ---------------- agenda.html : fusionnée avec ateliers.html, simple redirection
_red = '''<!doctype html><html><head><meta charset="utf-8"><title>Events · Hormones Zen</title><meta name="robots" content="noindex"><link rel="canonical" href="ateliers.html#agenda"><meta http-equiv="refresh" content="0; url=ateliers.html#agenda"></head><body><a href="ateliers.html#agenda">ateliers.html</a><script>location.replace('ateliers.html'+(location.hash||'#agenda'))</script></body></html>'''
open(os.path.join(OUT, 'agenda.html'), 'w', encoding='utf-8').write(_red)
