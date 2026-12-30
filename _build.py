# Générateur du site de l'association Hormones Zen (hormoneszen.com)
# python3 build.py  -> écrit les pages HTML à la racine
import json

SITE = 'https://hormoneszen.com/'
MAIL = 'contact@hormoneszen.com'
MAIL_AT = 'ateliers@hormoneszen.com'
MAIL_PR = 'presse@hormoneszen.com'
WA = '33763562515'
WA_TXT = '+33 7 63 56 25 15'
# Liens HelloAsso : à renseigner dès qu'ils sont connus ('' = bouton « bientôt »)
HA_ADH = ''
HA_DON = ''
HA_PAGE = 'https://www.helloasso.com/associations/hormoneszen'
RNA = 'W751286329'
SIEGE = '88 boulevard Saint-Germain, 75005 Paris'

NAV = [('index.html', 'Accueil'), ('association.html', 'L’association'), ('ateliers.html', 'Ateliers & agenda'), ('nyango.html', 'Nyango'),
       ('partenaires.html', 'Partenaires & presse'), ('soutenir.html', 'Nous soutenir')]

ICO = {
 'heart': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 21s-7.5-4.6-9.6-9.3C.9 8.1 3.3 4.5 6.9 4.5c2 0 3.4 1.1 5.1 3 1.7-1.9 3.1-3 5.1-3 3.6 0 6 3.6 4.5 7.2C19.5 16.4 12 21 12 21z"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" d="M3 6h18v12H3zM3 7l9 6 9-6"/></svg>',
 'wa': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 2s.8 2.3.9 2.5c.1.2 1.6 2.5 4 3.5 1.5.6 2.1.7 2.8.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>',
}


def mail(a=MAIL, sujet=''):
    q = ('?subject=' + sujet.replace(' ', '%20')) if sujet else ''
    return f'<a href="mailto:{a}{q}">{a}</a>'


def ha_btn(url, label, cls='btn btn-p'):
    if url:
        return f'<a class="{cls}" href="{url}" target="_blank" rel="noopener">{ICO["heart"]}{label}</a>'
    return f'<a class="{cls}" href="contact.html">{ICO["heart"]}{label}<small>bientôt en ligne sur HelloAsso, écrivez-nous</small></a>'


def page(fname, title, desc, body, current=None, body_class=''):
    url = SITE if fname == 'index.html' else SITE + fname
    nav = ''.join(f'<a href="{h}"' + (' aria-current="page"' if h == (current or fname) else '') + f'>{t}</a>' for h, t in NAV)
    ld = ''
    if fname == 'index.html':
        ld = '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "NGO", "name": "Hormones Zen",
            "alternateName": "Association Hormones Zen", "url": SITE,
            "logo": SITE + "assets/img/hormoneszen-logo-complet.png",
            "description": "Association loi 1901 d’éducation et de prévention en santé hormonale féminine : ateliers, conférences et cercles de femmes, de l’adolescence à la ménopause.",
            "email": MAIL, "address": {"@type": "PostalAddress", "streetAddress": "88 boulevard Saint-Germain", "postalCode": "75005", "addressLocality": "Paris", "addressCountry": "FR"},
            "founder": {"@type": "Person", "name": "Angélique Epee"},
            "sameAs": ["https://www.instagram.com/hormoneszen", "https://www.tiktok.com/@hormoneszen", "https://www.facebook.com/profile.php?id=61575293000595", "https://www.youtube.com/@HormoneZen"]
        }, ensure_ascii=False) + '</script>\n'
    html = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#F7FBF6">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="fr" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}en/{'' if fname == 'index.html' else fname}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Hormones Zen">
<meta property="og:image" content="{SITE}assets/img/hormoneszen-logo-complet.png">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="48x48" href="favicon.png?v=3">
<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png">
<link rel="apple-touch-icon" href="assets/img/hz-icon-180.png?v=3">
<link rel="stylesheet" href="assets/site.css?v=9">
<style>
.hz-logo{{width:100%;max-width:380px;}}
.brand img{{}}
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
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top" id="top">
 <div class="wrap">
  <a class="brand" href="index.html" aria-label="Hormones Zen, accueil"><img src="assets/img/hormoneszen-entete.webp" alt="Hormones Zen" width="198" height="60"></a>
  <button class="burger" aria-expanded="false" aria-controls="menu" onclick="var t=document.getElementById('top');var o=t.classList.toggle('nav-open');this.setAttribute('aria-expanded',o)"><span></span>Menu</button>
  <nav class="menu" id="menu" aria-label="Navigation principale">{nav}<a class="cta" href="contact.html">Contact</a></nav>
  <div class="lang" role="group" aria-label="Langue / Language"><a href="{fname}" aria-current="true" lang="fr">FR</a><a href="en/{fname}" lang="en" hreflang="en">EN</a></div>
 </div>
</header>
<main id="contenu">
{body}
</main>
<footer>
 <div class="wrap">
  <div class="foot">
   <div>
    <img class="fb" src="assets/img/hormoneszen-logo-pied.webp" alt="Hormones Zen" width="260" height="77">
    <p>Association loi 1901 d’éducation et de prévention en santé hormonale féminine, de l’adolescence à la ménopause. Toutes nos actions sont gratuites.</p>
   </div>
   <div><h4>L’association</h4><ul><li><a href="association.html">Qui sommes-nous</a></li><li><a href="ateliers.html">Ateliers et agenda</a></li><li><a href="ateliers.html#lives">Webinaires gratuits</a></li><li><a href="nyango.html">Nyango, en Afrique</a></li><li><a href="soutenir.html">Adhérer, faire un don</a></li><li><a href="menopause.html">Ménopause : campagne et sources</a></li></ul></div>
   <div><h4>Collectivités</h4><ul><li><a href="partenaires.html">Devenir partenaire</a></li><li><a href="partenaires.html#presse">Espace presse</a></li><li><a href="contact.html">Organiser un atelier</a></li></ul></div>
   <div><h4>Nous suivre</h4><ul><li><a href="https://www.instagram.com/hormoneszen" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/profile.php?id=61575293000595" target="_blank" rel="noopener">Facebook</a></li><li><a href="https://www.tiktok.com/@hormoneszen" target="_blank" rel="noopener">TikTok</a></li><li><a href="https://www.youtube.com/@HormoneZen" target="_blank" rel="noopener">YouTube</a></li></ul></div>
  </div>
  <div class="legal"><span>© 2026 Association Hormones Zen · {SIEGE}</span><span><a href="mentions-legales.html">Mentions légales</a> · <a href="confidentialite.html">Confidentialité</a></span></div>
  <p style="font-size:.82rem;margin-top:14px;opacity:.8">Les actions de l’association sont éducatives et préventives. Elles ne remplacent pas une consultation médicale.</p>
 </div>
</footer>
<script src="assets/anim.js?v=1" defer></script>
</body>
</html>
'''
    open(fname, 'w', encoding='utf-8').write(html)


def band(t, p, btn):
    return f'<section><div class="wrap"><div class="band"><div><h2>{t}</h2><p>{p}</p></div>{btn}</div></div></section>'


# ---------------- Accueil
page('index.html', 'Hormones Zen · Association de santé hormonale féminine, Paris',
     'Hormones Zen, association loi 1901 : webinaires, ateliers et conférences gratuits sur la santé hormonale des femmes, de l’adolescence à la ménopause, avec les mairies, les MVAC et les associations.',
     f'''<section class="hero"><div class="wrap">
 <div>
  <span class="eyebrow">Association loi 1901 · actions gratuites</span>
  <h1>Comprendre son corps, à chaque âge de la vie</h1>
  <p class="lead">Hormones Zen informe gratuitement sur la santé hormonale des femmes, à tous les âges : webinaires en ligne, ateliers, conférences et cercles de femmes, avec les mairies, les MVAC, les centres sociaux et les associations.</p>
  <div class="btns"><a class="btn btn-p" href="ateliers.html#lives">Les webinaires gratuits</a><a class="btn btn-o" href="ateliers.html">Nos ateliers</a></div>
 </div>
 <figure class="photo"><img src="assets/img/ph-amies-foret.webp" alt="Trois amies souriantes font la fête dans un jardin verdoyant" width="1200" height="953" style="aspect-ratio:5/4;object-position:50% 25%"></figure>
</div></section>

<section class="mist"><div class="wrap"><div class="card"><span class="tag">Janvier 2027</span><h3>Une campagne nationale sur la ménopause</h3><p>Santé publique France lance en janvier une campagne d’information. Nous relaierons ses messages, et nous partageons dès maintenant les sources publiques pour bien s’informer.</p><a class="more" href="menopause.html">La campagne et nos sources →</a></div></div></section>


<section><div class="wrap">
 <div class="sec-head"><span class="eyebrow">Notre mission</span><h2>Que chaque femme sache ce qui se passe dans son corps, et quand consulter</h2>
 <p>Règles douloureuses, fertilité, grossesse, périménopause : la santé hormonale touche toutes les femmes, à tous les âges. Pourtant l’information de prévention reste rare et souvent mal adaptée. Hormones Zen veut changer cela, avec des rencontres simples, chaleureuses et sans jugement.</p></div>
 <div class="grid g4">
  <div class="card"><h3>Webinaires gratuits</h3><p>Chaque jeudi soir, de janvier à mars 2027 : une heure en direct pour comprendre la périménopause et poser ses questions.</p><a class="more" href="ateliers.html#lives">Le programme →</a></div>
  <div class="card"><h3>Ateliers collectifs</h3><p>Alimentation, cycles, ménopause : des thèmes concrets, expliqués simplement, avec des dégustations et des gestes à refaire chez soi.</p><a class="more" href="ateliers.html">Voir les ateliers →</a></div>
  <div class="card"><h3>Conférences de prévention</h3><p>Pour un public large, dans une mairie, une MVAC, une médiathèque ou un événement : comprendre, défaire les idées reçues, savoir quand consulter.</p><a class="more" href="ateliers.html#formats">Les formats →</a></div>
  <div class="card"><h3>Cercles de femmes</h3><p>Des temps de parole où chacune peut s’exprimer sans être jugée, partager son expérience et repartir moins seule.</p><a class="more" href="ateliers.html#agenda">L’agenda →</a></div>
 </div>
</div></section>

<section class="alt"><div class="wrap split">
 <div>
  <span class="eyebrow">Pour qui</span><h2>Toutes les femmes, des jeunes filles aux femmes ménopausées</h2>
  <p>Nos actions s’adressent aux adolescentes, aux femmes en âge de procréer, aux futures et jeunes mamans, et aux femmes en périménopause et ménopause.</p>
  <ul class="checks"><li>Un langage clair, sans jargon</li><li>Des repères pour savoir quand consulter un médecin ou une sage-femme</li><li>Des approches naturelles présentées avec discernement</li><li>Un ancrage dans les cultures et les cuisines de chacune</li></ul>
 </div>
 <figure class="portrait"><img src="assets/img/angelique-epee-conference.webp" alt="Angélique Epee animant une conférence de prévention sur la santé hormonale des femmes" width="960" height="1200" loading="lazy" style="aspect-ratio:4/5;object-position:50% 20%"><figcaption>Angélique Epee<span>Conférence de prévention</span></figcaption></figure>
</div></section>

<section><div class="wrap split">
 <div>
  <span class="eyebrow">Action humanitaire · Afrique</span><h2>Nyango, une appli qui parle aux futures mamans</h2>
  <p>88 réponses audio gratuites pour accompagner la grossesse dans les villages d’Afrique francophone, même sans savoir lire et sans internet. L’association la diffuse uniquement en Afrique, auprès des femmes qui en ont le plus besoin.</p>
  <div class="btns"><a class="btn btn-p" href="nyango.html">Découvrir Nyango</a></div>
 </div>
 <figure class="portrait" style="max-width:260px"><img src="assets/img/ny1.webp" alt="Écran d’accueil de l’application Nyango" width="390" height="780" style="aspect-ratio:390/780"><figcaption>Nyango<span>88 réponses audio</span></figcaption></figure>
</div></section>

<section><div class="wrap">
 <div class="sec-head center"><span class="eyebrow">Agir ensemble</span><h2>Trois manières de nous rejoindre</h2></div>
 <div class="grid g3">
  <div class="card"><h3>Vous êtes une mairie ou une structure</h3><p>Accueillez gratuitement un atelier ou une conférence dans votre commune, votre MVAC, votre centre social ou votre association.</p><a class="more" href="partenaires.html">Devenir partenaire →</a></div>
  <div class="card"><h3>Vous voulez participer</h3><p>Retrouvez les prochaines dates et soyez prévenue des nouveaux ateliers près de chez vous.</p><a class="more" href="ateliers.html#agenda">Voir l’agenda →</a></div>
  <div class="card"><h3>Vous voulez nous soutenir</h3><p>Adhérez à l’association ou faites un don : chaque soutien permet d’ouvrir de nouveaux ateliers gratuits.</p><a class="more" href="soutenir.html">Nous soutenir →</a></div>
 </div>
</div></section>
''' + band('Organiser un atelier dans votre commune', 'Écrivez-nous en indiquant votre structure, votre public et vos disponibilités. Nous construisons le format avec vous.', f'<a class="btn btn-g" href="mailto:{MAIL_AT}?subject=Organiser%20un%20atelier">{ICO["mail"]}{MAIL_AT}</a>'))

# ---------------- L'association
page('association.html', 'L’association · Hormones Zen',
     'Hormones Zen, association loi 1901 fondée par Angélique Epee, naturopathe : objet, valeurs et fonctionnement.',
     f'''<section class="p-hero"><div class="wrap ph-split"><div>
 <span class="eyebrow">Qui sommes-nous</span><h1>Une association d’éducation à la santé hormonale féminine</h1>
 <p class="lead">Hormones Zen est une association loi 1901, dont le siège est à Paris. Elle agit exclusivement dans le champ de l’éducation pour la santé et de l’intérêt général.</p>
</div>
 <figure class="photo"><img src="assets/img/ph-mere-fille.webp" alt="Maman qui serre sa fille dans ses bras et l’embrasse sur le front" width="900" height="901" style="aspect-ratio:1/1;object-position:50% 25%"></figure>
</div></section>
<section><div class="wrap narrow">
 <div>
  <h2>Notre objet</h2>
  <ul class="checks">
   <li>La prévention et l’éducation à la santé hormonale féminine, à tous les âges de la vie</li>
   <li>L’organisation d’ateliers collectifs, de conférences, de séminaires et de cercles de femmes : déséquilibres hormonaux, fertilité, maternité, ménopause</li>
   <li>La promotion des approches naturopathiques, de la phytothérapie et des médecines traditionnelles africaines appliquées à la santé féminine</li>
   <li>La diffusion d’informations scientifiques et pratiques au grand public</li>
   <li>Des partenariats avec des professionnels de santé, des associations communautaires et des institutions publiques</li>
   <li>La publication de supports éducatifs : guides, livres, contenus numériques</li>
  </ul>
  <p class="notice">L’association ne réalise aucune consultation médicale individuelle ni aucune prestation de soin.</p>
 </div>
</div></section>
<section class="alt"><div class="wrap split">
 <div>
 <span class="eyebrow">La fondatrice</span><h2>Angélique Epee, naturopathe</h2>
 <p>Angélique Epee est naturopathe, spécialisée dans la santé hormonale féminine. Dans sa pratique, elle relie la naturopathie moderne, la médecine traditionnelle chinoise et les savoirs ancestraux africains.</p>
 <p>Certifiée naturopathe, elle a complété ses études par des séjours en Inde, dans des centres ayurvédiques, et en Chine, auprès d’un spécialiste de médecine traditionnelle chinoise qui a plus de vingt ans d’expérience. Des retraites spirituelles au Costa Rica, au Pérou et surtout au Cameroun ont approfondi sa connaissance des pratiques de guérison traditionnelles.</p>
 <p>Elle est l’autrice de la collection Hormones Zen, quatre livres pour chaque saison de la vie d’une femme : <i>Adolescence &amp; Hormones</i>, <i>La Femme que je suis</i>, <i>Les Saisons d’une Maman</i> et <i>Ménopause &amp; Renaissance</i>. Ses consultations, ses interventions en entreprise, ses livres et l’appli Mafo sont portés par son entreprise, <a href="https://mussima.fr" target="_blank" rel="noopener">Mussima</a>, centrée sur la périménopause et la ménopause. L’association porte toutes les actions gratuites : webinaires, ateliers dans les mairies et les associations, et l’appli Nyango en Afrique.</p>
 <a href="https://mussima.fr" target="_blank" rel="noopener" style="display:inline-block;margin-top:6px"><img src="assets/img/mussima-logo-2026.webp" alt="Logo de Mussima" width="200" height="105" style="width:200px;height:auto;background:#fff;border-radius:14px;padding:8px"></a>
 </div>
 <figure class="portrait"><img src="assets/img/angelique-epee.webp" alt="Angélique Epee, naturopathe, fondatrice et présidente de l’association Hormones Zen" width="1254" height="1254" loading="lazy"><figcaption>Angélique Epee<span>Fondatrice et présidente</span></figcaption></figure>
</div></section>
<section><div class="wrap narrow">
 <span class="eyebrow">Nos valeurs</span><h2>Ce qui guide nos actions</h2>
 <div class="grid g3" style="margin-top:20px">
  <div class="card"><h3>Comprendre avant d’agir</h3><p>Expliquer le corps sans jargon, pour que chacune puisse faire ses propres choix.</p></div>
  <div class="card"><h3>Un pont vers le soin</h3><p>Le naturel avec discernement, toujours en complément du suivi médical.</p></div>
  <div class="card"><h3>Sans jugement</h3><p>Chaque femme parle librement, des plus timides aux plus volubiles.</p></div>
 </div>
 <h2 style="margin-top:40px">L’association en bref</h2>
 <dl class="kv"><dt>Forme</dt><dd>Association loi 1901</dd><dt>Siège</dt><dd>{SIEGE}</dd><dt>Numéro RNA</dt><dd>{RNA}</dd><dt>Présidente</dt><dd>Angélique Epee</dd><dt>Contact</dt><dd>{mail()}</dd></dl>
</div></section>
''' + band('Rejoignez l’association', 'Adhérer, c’est soutenir la prévention et être prévenue en priorité des ateliers.', '<a class="btn btn-g" href="soutenir.html">Adhérer ou donner</a>'))

# ---------------- Ateliers
page('ateliers.html', 'Ateliers, conférences et agenda · Hormones Zen',
     'Les ateliers, conférences, webinaires et cercles de femmes gratuits de l’association Hormones Zen : prochaines dates et thèmes pour les mairies, MVAC, centres sociaux et associations.',
     f'''<section class="p-hero"><div class="wrap narrow">
 <span class="eyebrow">Ateliers, conférences et agenda · tout est gratuit</span><h1>Apprendre ensemble, dans la bonne humeur</h1>
 <p class="lead">Webinaires, ateliers, conférences et cercles de femmes, des jeunes filles aux femmes ménopausées. Plus qu’un cours, un temps d’échange où chacune repart avec des gestes concrets. De janvier à mars 2027, un webinaire chaque jeudi ; de février à juin, un atelier par mois.</p>
 <div class="btns" style="justify-content:center"><a class="btn btn-p" href="#agenda">Les prochaines dates</a><a class="btn btn-o" href="#formats">Accueillir un atelier</a></div>
</div></section>
<div id="agenda"></div>
<section class="mist" id="lives"><div class="wrap">
 <div class="sec-head"><span class="eyebrow">Webinaires gratuits · janvier à mars</span><h2>La périménopause, chaque jeudi à 20&nbsp;h&nbsp;30</h2></div>
 <div class="event" style="grid-template-columns:1fr">
 <div>
 <p class="lead">De janvier à mars 2027, un webinaire gratuit chaque jeudi pour comprendre la périménopause et la ménopause, poser vos questions en direct et repartir avec des repères concrets. Live en direct avec Angélique Epee, naturopathe.</p>
 <ul class="event-meta">
   <li><b>Jeudi 21 janvier</b> · Suis-je en périménopause ? Les premiers signes</li>
   <li><b>Jeudi 28 janvier</b> · L’épuisement, le symptôme dont on ne parle pas</li>
   <li><b>Jeudi 4 février</b> · Le sommeil et les réveils à 3 h du matin</li>
   <li><b>Jeudi 11 février</b> · Le brouillard mental</li>
   <li><b>Jeudi 18 février</b> · L’humeur, l’anxiété et la colère</li>
   <li><b>Jeudi 25 février</b> · Intimité et libido</li>
   <li><b>Jeudi 4 mars</b> · La prise de poids et le métabolisme</li>
   <li><b>Jeudi 11 mars</b> · Muscle, os et renforcement</li>
   <li><b>Jeudi 18 mars</b> · Le traitement hormonal de la ménopause (THM) : en parler avec son médecin</li>
   <li><b>Jeudi 25 mars</b> · Plantes et compléments : ce que l’on sait, les précautions</li>
 </ul>
 <p class="muted" style="margin:10px 0 0">Une campagne nationale sur la ménopause est annoncée pour janvier 2027. <a href="menopause.html" >La campagne et nos sources officielles</a></p>
 <p class="muted" style="margin:10px 0 0">Heure de Paris (20 h 30 à Douala et Yaoundé, 19 h 30 à Abidjan et Dakar).</p>
 <div class="btns"><a class="btn btn-p" href="telechargements/lives-jeudi-2027.ics" download>Ajouter les 10 webinaires à mon agenda</a><a class="btn btn-o" href="https://mussima.fr/mafo/app/#communaute">M’inscrire dans l’appli Mafo</a></div>
 </div>
 </div>
</div></section>
<section id="soupe-joumou"><div class="wrap split">
 <div>
  <span class="eyebrow">Prochain atelier · dimanche 24 janvier 2027</span><h2>La soupe joumou : cuisiner la liberté, jouer l’histoire</h2>
  <p>Hormones Zen s’associe à l’association <b>Kafe Kiltirel</b> pour une journée autour de la soupe joumou, plat de la liberté haïtienne inscrit au patrimoine de l’UNESCO depuis 2021. Le matin, on la cuisine ensemble (atelier végétarien) et on partage le repas ; l’après-midi, on rejoue en trois actes la Révolution qui a mené à l’indépendance d’Haïti, le 1<sup>er</sup> janvier 1804.</p>
  <p><b>L’intervention d’Angélique, naturopathe : « Les bienfaits des épices haïtiennes et africaines, entre santé, traditions et héritage ancestral ».</b> Clou de girofle, thym, ail, piment, gingembre… les épices qui parfument la soupe joumou et nos cuisines ont aussi une histoire de soin. Leurs usages traditionnels pour la digestion, la vitalité et le bien-être, comment les intégrer au quotidien, et ce que les savoirs transmis par nos aînées nous apprennent encore aujourd’hui.</p>
  <ul class="event-meta">
   <li><b>Quand</b> · dimanche 24 janvier 2027, 10 h – 16 h 45</li>
   <li><b>Où</b> · Centre Rosa Parks, Paris 19<sup>e</sup></li>
   <li><b>Avec</b> · Christie Baz, médiatrice culturelle et autrice, et le conteur Félicien</li>
   <li><b>Pour qui</b> · 10 à 40 personnes, jeux et animations pour les enfants</li>
  </ul>
  <div class="btns"><a class="btn btn-p" href="mailto:contact.kafekiltirel@gmail.com?subject=R%C3%A9servation%20soupe%20joumou%2024%20janvier">{ICO["mail"]}Réserver auprès de Kafe Kiltirel</a></div>
 </div>
 <figure class="portrait"><img src="assets/img/atelier-soupe-joumou-2027.webp" alt="Affiche de la journée La soupe joumou, avec Kafe Kiltirel et Hormones Zen, le 24 janvier 2027 au Centre Rosa Parks, Paris 19e" width="900" height="1272" loading="lazy" style="aspect-ratio:900/1272"></figure>
</div></section>
<section class="alt" id="mensuels"><div class="wrap narrow">
 <span class="eyebrow">Ateliers mensuels · février à juin 2027</span><h2>Un atelier par mois, cinq thèmes</h2>
 <p>Cinq thèmes, cinq rendez-vous. Dates et lieux en cours de programmation avec nos structures partenaires : ils seront annoncés ici.</p>
 <ul class="tl tl-v">
  <li><a class="tl-pic" href="assets/img/atelier-2027-fevrier.webp?v=3" target="_blank" rel="noopener"><img src="assets/img/atelier-2027-fevrier.webp?v=3" alt="Affiche de l’atelier : Stress, cortisol et hormones : sortir du mode survie à la périménopause." width="900" height="985" loading="lazy"></a><div><span class="d">Février 2027</span><b>Stress, cortisol et hormones : sortir du mode survie à la périménopause.</b> Pourquoi, à partir de la quarantaine, les fluctuations hormonales rendent plus sensible au stress et à la charge mentale, et des gestes simples pour retrouver le calme. Pour les femmes de 35 à 60 ans.</div></li>
  <li><a class="tl-pic" href="assets/img/atelier-2027-mars.webp?v=3" target="_blank" rel="noopener"><img src="assets/img/atelier-2027-mars.webp?v=3" alt="Affiche de l’atelier : Plantes, épices et solutions naturelles : la pharmacie de la nature pour la périménopause et la ménopause." width="900" height="985" loading="lazy"></a><div><span class="d">Mars 2027</span><b>Plantes, épices et solutions naturelles : la pharmacie de la nature pour la périménopause et la ménopause.</b> Bouffées de chaleur, sommeil, humeur : tisanes, épices et plantes, leurs usages et leurs précautions, et quand demander un avis médical. Avec dégustation. Pour les femmes de 35 à 65 ans.</div></li>
  <li><a class="tl-pic" href="assets/img/atelier-2027-avril.webp?v=3" target="_blank" rel="noopener"><img src="assets/img/atelier-2027-avril.webp?v=3" alt="Affiche de l’atelier : Règles douloureuses, règles abondantes et syndrome prémenstruel : quand tout s’intensifie à la périménopause." width="900" height="985" loading="lazy"></a><div><span class="d">Avril 2027</span><b>Règles douloureuses, règles abondantes et syndrome prémenstruel : quand tout s’intensifie à la périménopause.</b> Pourquoi les douleurs et les symptômes s’aggravent vers la quarantaine, les signes qui justifient une consultation, et des solutions du quotidien. Pour les femmes de 35 à 55 ans.</div></li>
  <li><a class="tl-pic" href="assets/img/atelier-2027-mai.webp?v=3" target="_blank" rel="noopener"><img src="assets/img/atelier-2027-mai.webp?v=3" alt="Affiche de l’atelier : Épuisée à la quarantaine : charge mentale, sommeil et périménopause." width="900" height="985" loading="lazy"></a><div><span class="d">Mai 2027</span><b>Épuisée à la quarantaine : charge mentale, sommeil et périménopause.</b> Un moment pour les femmes qui jonglent entre enfants, travail et parents vieillissants au moment où leurs hormones changent, pour déposer le poids de la charge et repartir avec des ressources. Spécial fête des mères. Pour les femmes de 35 à 60 ans.</div></li>
  <li><a class="tl-pic" href="assets/img/atelier-2027-juin.webp?v=3" target="_blank" rel="noopener"><img src="assets/img/atelier-2027-juin.webp?v=3" alt="Affiche de l’atelier : Bien manger pendant la périménopause et la ménopause : l’assiette qui accompagne la transition." width="900" height="985" loading="lazy"></a><div><span class="d">Juin 2027</span><b>Bien manger pendant la périménopause et la ménopause : l’assiette qui accompagne la transition.</b> Les changements du corps après 40 ans (poids, muscles, os, énergie) et les ajustements alimentaires utiles. Avec dégustations et recettes d’inspiration africaine. Pour les femmes de 35 à 70 ans.</div></li>
 </ul>
 <p class="mini">Nos ateliers sont des temps d’information et d’échange. Ils ne remplacent pas un avis médical.</p>
 <div class="card" style="margin-top:24px"><h3>Être prévenue des dates</h3><p>Pour savoir dès qu’un de ces ateliers est programmé près de chez vous, écrivez-nous ou suivez <b>@hormoneszen</b> sur Instagram et Facebook.</p><div class="btns"><a class="btn btn-p" href="mailto:{MAIL}?subject=Me%20pr%C3%A9venir%20des%20prochains%20ateliers">{ICO["mail"]}Être prévenue</a><a class="btn btn-o" href="https://wa.me/{WA}" target="_blank" rel="noopener">{ICO["wa"]}WhatsApp</a></div></div>
 </div></section>
<section><div class="wrap split">
 <div>
  <span class="eyebrow">Notre dernier atelier</span><h2>Ménopause &amp; Renaissance au MINA</h2>
  <p>Le 5 décembre 2026, l’association a animé un atelier-conférence au MINA, le marché de créateur·ice·s africain·e·s, à Paris. Une dizaine de femmes, près d’une heure et demie d’échanges : comprendre la transition hormonale, reconnaître les changements, repartir avec des repères concrets.</p>
  <p>Pas de cours magistral, mais un temps de partage où chacune a pris la parole, des plus timides aux plus volubiles. C’est cette méthode que nous proposons aux mairies et aux structures.</p>
  <div class="btns"><a class="btn btn-p" href="mailto:{MAIL_AT}?subject=Organiser%20un%20atelier">{ICO["mail"]}Accueillir cet atelier</a></div>
 </div>
 <figure class="portrait"><img src="assets/img/atelier-mina-2026.webp" alt="Affiche de l’atelier-conférence Ménopause et Renaissance au MINA, le 5 décembre 2026" width="800" height="875"><figcaption>Ménopause &amp; Renaissance<span>MINA, Paris, 5 décembre 2026</span></figcaption></figure>
</div></section>
<section class="alt" id="themes"><div class="wrap">
 <div class="sec-head"><span class="eyebrow">À la demande</span><h2>Nos ateliers et conférences</h2><p class="lead">Des thèmes que nous animons pour votre public, à la date qui vous convient.</p></div>
 <figure class="photo"><img src="assets/img/ph-atelier-salle.webp" alt="Des participantes et des participants attentifs, assis autour de tables dans une salle lumineuse" width="1600" height="800" loading="lazy" style="aspect-ratio:2/1;object-position:50% 60%;margin-bottom:34px"></figure>
 <div class="grid g2">
  <div class="card"><span class="tag">Alimentation · tous âges</span><h3>Ton corps change, ton assiette aussi</h3><p><b>Manger juste, de l’adolescence à la ménopause.</b> Ce dont le corps a besoin à chaque âge, expliqué simplement, avec des dégustations de jus, de fruits et de légumes pendant l’exposé.</p><p class="mini">Environ 1 heure · jusqu’à 30 personnes</p></div>
  <div class="card"><span class="tag">Ménopause</span><h3>Ménopause &amp; Renaissance</h3><p><b>Et si la ménopause était ton meilleur recommencement ?</b> Comprendre la transition hormonale, reconnaître les changements, trouver des repères concrets (alimentation, activité physique, sommeil), savoir quand consulter, et faire de ce passage une nouvelle étape.</p><p class="mini">30 minutes à 1 h 30 avec les échanges · ouvert à toutes et tous</p></div>
 </div>
 <figure style="margin:34px auto 0;max-width:min(280px,50%)"><img src="assets/img/angelique-epee-conference.webp" alt="Angélique Epee animant une conférence sur la santé hormonale des femmes" width="960" height="1200" loading="lazy" style="width:100%;aspect-ratio:4/3;object-fit:cover;object-position:50% 20%;border-radius:22px;box-shadow:var(--shadow)"></figure>
 <p class="center" style="margin-top:24px">D’autres thèmes peuvent être construits sur mesure : cycles et syndrome prémenstruel, adolescence, grossesse et post-partum, stress et sommeil.</p>
</div></section>
<section id="formats"><div class="wrap split">
 <div>
  <span class="eyebrow">Comment ça se passe</span><h2>Une méthode éprouvée</h2>
  <ol class="steps">
   <li><b>En amont</b>, nous construisons le format avec vous : public, durée, lieu, jauge, thème.</li>
   <li><b>Nous allons à la rencontre des participantes</b> avant l’atelier, pour que chacune se sente attendue.</li>
   <li><b>Pendant l’atelier</b>, pas de lecture de diapositives : des explications claires, des expériences partagées, des recettes et des conseils dans les deux sens.</li>
   <li><b>Chacune prend la parole</b>, des plus timides aux plus volubiles, sans jugement.</li>
   <li><b>À la fin</b>, chaque participante repart avec des repères concrets et des ressources gratuites.</li>
  </ol>
 </div>
 <div class="card">
  <h3>Pour les organisateurs</h3>
  <ul class="checks"><li>Mairies et MVAC (maisons de la vie associative et citoyenne)</li><li>Centres sociaux, maisons des associations</li><li>Médiathèques, maisons de santé, PMI</li><li>Associations de femmes et communautaires</li><li>Événements, salons, marchés de créateurs</li></ul>
  <p class="mini">Nos interventions sont gratuites pour les mairies, les MVAC et les associations. Entreprises : les ateliers et conférences sont proposés par <a href="https://mussima.fr/accompagnements.html#entreprise" target="_blank" rel="noopener">Mussima</a>.</p>
  <a class="btn btn-p" href="mailto:{MAIL_AT}?subject=Organiser%20un%20atelier">{ICO["mail"]}Organiser un atelier</a>
 </div>
</div></section>
<section class="alt"><div class="wrap narrow">
 <span class="eyebrow">Ressources gratuites</span><h2>Pour aller plus loin après l’atelier</h2>
 <p>Les participantes repartent avec des ressources gratuites créées par Angélique Epee : les fiches et la série audio de l’application <a href="https://mussima.fr/mafo.html" target="_blank" rel="noopener">Mafo</a> pour la périménopause et la ménopause, l’application audio <a href="nyango.html">Nyango</a> pour la grossesse, et le podcast HormonesZen sur <a href="https://open.spotify.com/show/4NzC1UsA0jLHVyaeM6UFED" target="_blank" rel="noopener">Spotify</a>.</p>
 <p>Nos rencontres informent et orientent. Elles ne remplacent pas une consultation avec un médecin, un gynécologue ou une sage-femme. Pour les informations officielles : <a href="https://www.sante.fr/menopause-perimenopause" target="_blank" rel="noopener">l’espace ménopause de Santé.fr</a>. Entre 45 et 50 ans, l’Assurance maladie propose aussi « Mon bilan prévention ». <a href="menopause.html">La campagne 2027 et toutes nos sources</a>.</p>
</div></section>
''' + band('Un atelier pour votre public ?', 'Dites-nous qui vous accueillez et quand : nous vous répondons avec une proposition.', f'<a class="btn btn-g" href="mailto:{MAIL_AT}?subject=Organiser%20un%20atelier">{ICO["mail"]}Nous écrire</a>'))

# ---------------- Ménopause 2027
page('menopause.html', 'Ménopause : la campagne nationale 2027 et nos sources · Hormones Zen',
     'La campagne nationale sur la ménopause annoncée pour janvier 2027, et les sources publiques pour s’informer : Santé.fr, ameli.fr, ministère de la Santé.',
     f'''<section class="p-hero"><div class="wrap ph-split"><div>
 <span class="eyebrow">Ménopause · janvier 2027</span><h1>2027 : on parle enfin de la ménopause</h1>
 <p class="lead">Santé publique France lance en janvier 2027 une campagne nationale d’information sur la ménopause. Hormones Zen s’en réjouit et relaiera ses messages dans ses ateliers et ses rencontres en ligne.</p>
 <div class="btns"><a class="btn btn-p" href="https://sante.gouv.fr/prevention-en-sante/sante-des-populations/sante-des-femmes/article/la-menopause-s-informer-et-en-parler" target="_blank" rel="noopener">L’annonce du ministère</a><a class="btn btn-o" href="ateliers.html">Nos ateliers</a></div>
</div>
 <figure class="photo"><img src="assets/img/ph-rire-foulard.webp" alt="Femme qui rit aux éclats, une étole colorée sur les cheveux" width="900" height="769" style="aspect-ratio:1/1;object-position:50% 40%"></figure>
</div></section>
<section><div class="wrap split">
 <div><span class="eyebrow">Notre rôle</span><h2>Prolonger cette information, près de chez vous</h2>
 <p>La ménopause est une étape naturelle de la vie. Nous aidons chaque femme à la comprendre, à en parler sans tabou et à savoir quand consulter, dans un lieu où l’on peut poser ses questions sans être jugée.</p>
 <p>Dès que les vidéos de la campagne seront en ligne, leurs liens seront ajoutés ici.</p></div>
 <div class="card"><h3>L’essentiel à retenir</h3><ul class="checks"><li>La périménopause commence en moyenne vers 47 ans, la ménopause vers 51 ans</li><li>La ménopause est confirmée après 12 mois sans règles</li><li>Alimentation variée, mouvement, sommeil : l’hygiène de vie compte</li><li>Des traitements existent : parlez-en à un médecin, un gynécologue ou une sage-femme</li><li>Plantes et compléments : demandez toujours l’avis d’un professionnel de santé</li></ul></div>
</div></section>
<section class="alt" id="sources"><div class="wrap narrow">
 <span class="eyebrow">Nos sources</span><h2>Où trouver une information fiable</h2>
 <p>Nos contenus sur la ménopause s’appuient sur les informations publiques suivantes.</p>
 <ul class="checks"><li><b>Santé.fr</b> : <a href="https://www.sante.fr/menopause-perimenopause" target="_blank" rel="noopener">l’espace ménopause et périménopause</a></li><li><b>Santé.fr</b> : <a href="https://www.sante.fr/menopause-perimenopause/symptomes-menopause" target="_blank" rel="noopener">les symptômes</a></li><li><b>Santé.fr</b> : <a href="https://www.sante.fr/menopause-perimenopause/vivre-au-mieux-menopause" target="_blank" rel="noopener">vivre au mieux la ménopause (hygiène de vie, plantes et compléments)</a></li><li><b>Santé.fr</b> : <a href="https://www.sante.fr/menopause-perimenopause/traitements-pour-menopause" target="_blank" rel="noopener">les traitements</a></li><li><b>Ameli.fr</b> : <a href="https://www.ameli.fr/assure/sante/themes/menopause" target="_blank" rel="noopener">le dossier ménopause de l’Assurance maladie</a></li><li><b>Ameli.fr</b> : <a href="https://www.ameli.fr/assure/sante/themes/menopause/perimenopause-premenopause-symptomes-et-contraception" target="_blank" rel="noopener">périménopause et contraception</a></li><li><b>Ameli.fr</b> : <a href="https://www.ameli.fr/assure/sante/themes/menopause/traitement" target="_blank" rel="noopener">mode de vie et traitement</a></li><li><b>Ameli.fr</b> : <a href="https://www.ameli.fr/assure/sante/themes/menopause/le-sommeil-la-menopause" target="_blank" rel="noopener">le sommeil à la ménopause</a></li><li><b>Mon bilan prévention</b> : <a href="https://www.sante.fr/mon-bilan-prevention" target="_blank" rel="noopener">un rendez-vous pris en charge à 100 %, notamment entre 45 et 50 ans</a></li><li><b>Ministère de la Santé</b> : <a href="https://sante.gouv.fr/prevention-en-sante/sante-des-populations/sante-des-femmes/article/la-menopause-s-informer-et-en-parler" target="_blank" rel="noopener">les Assises de la ménopause et les mesures annoncées</a></li><li><b>Anses</b> : <a href="https://www.anses.fr/fr/system/files/NUT-Sy-phytoestrogenes.pdf" target="_blank" rel="noopener">les phyto-œstrogènes (synthèse, PDF)</a></li></ul>
 <div class="card" style="margin:18px 0 20px"><h3>Le guide officiel pour parler de ménopause</h3><p>Publié par la Direction générale de la Santé pour les créateurs de contenu : définitions, symptômes, mots à préférer et signes qui doivent amener à consulter.</p><div class="btns"><a class="btn btn-p" href="https://sante.gouv.fr/sites/sante-gouv/files/2026-12/guide_de_bonnes_pratiques_pour_parler_de_menopause.pdf" target="_blank" rel="noopener">Lire le guide (PDF)</a></div></div>
 <p class="mini">Hormones Zen est une association indépendante. Elle n’est ni partenaire ni mandatée par ces organismes. Liste établie en décembre 2026.</p>
</div></section>
''')

# ---------------- Agenda
# ---------------- Nyango (même présentation que mussima.fr/nyango.html, plus le volet humanitaire)
NY_MUSSIMA = '<section class="p-hero"><div class="wrap">\n <div class="logo-box"><img src="assets/img/nyango-logo.webp" alt="Logo Nyango : femme enceinte au turban, tons orangés" width="420" height="840"></div>\n <div><span class="tag ny">Appli grossesse · gratuite</span><h1>Nyango, ma grossesse en questions</h1>\n <p class="lead">Une application qui parle. 88 réponses audio, écrites par Angélique Epee, pour accompagner les futures mamans pendant la grossesse et les premiers jours du bébé. Même sans savoir lire. Même sans internet. Diffusée uniquement en Afrique.</p>\n <p style="font-weight:700;margin:0 0 18px"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" style="vertical-align:-3px;margin-right:6px"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18" fill="none" stroke="currentColor" stroke-width="2"/></svg>En français et en anglais, à l’oral et à l’écrit. Versions écrites dans 7 autres langues en préparation.</p>\n <div class="btns"><a class="btn btn-ny" href="https://mussima.fr/telechargements/Nyango.apk" download><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.6 9.5l1.7-3a.4.4 0 00-.7-.4l-1.7 3a10.3 10.3 0 00-9.8 0l-1.7-3a.4.4 0 00-.7.4l1.7 3A9.6 9.6 0 002 17h20a9.6 9.6 0 00-4.4-7.5zM7.5 14.2a1 1 0 110-2 1 1 0 010 2zm9 0a1 1 0 110-2 1 1 0 010 2z"/></svg>Télécharger pour Android</a><a class="btn btn-ny-o" href="https://mussima.fr/nyango/app/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg>Essayer en ligne</a></div></div>\n</div></section>\n\n<section class="alt"><div class="wrap split">\n <div><span class="eyebrow" style="color:var(--ny)">Pour qui</span><h2>Pour les femmes que l’information n’atteint pas</h2>\n <p>Dans beaucoup de villages d’Afrique francophone, les futures mamans sont loin d’un centre de santé, lisent peu, et sont souvent très jeunes. Nyango leur apporte les bonnes informations, dans une voix rassurante, sur le téléphone qu’elles ont déjà.</p>\n <ul class="checks"><li><b>88 réponses audio</b> courtes, en français et en anglais, avec des mots simples</li><li><b>Les signes de danger</b> en tête de l’appli : quand aller tout de suite au centre de santé</li><li><b>Un calendrier illustré</b>, mois par mois, avec les gestes à faire</li><li><b>Fonctionne sans internet</b> une fois installée</li><li><b>Se partage par WhatsApp</b>, d’une femme à l’autre</li></ul></div>\n <div class="phones"><div class="phone"><img src="assets/img/ny1.webp" alt="Écran d’accueil de Nyango : écouter l’introduction et signes de danger" width="390" height="780" loading="lazy"></div><div class="phone"><img src="assets/img/ny2.webp" alt="Calendrier de grossesse de Nyango, mois 1" width="390" height="780" loading="lazy"></div></div>\n</div></section>\n\n<section><div class="wrap narrow center">\n <span class="eyebrow" style="color:var(--ny)">Notre engagement</span><h2>Un pont vers le soin, jamais un substitut</h2>\n <p class="lead">Nyango ne remplace ni la sage-femme, ni l’infirmière, ni le médecin. Elle aide à poser les bonnes questions, à reconnaître les signes d’alerte et à se rendre au centre de santé au bon moment.</p>\n</div></section>\n\n<section class="alt" id="telecharger"><div class="wrap split">\n <div><span class="eyebrow" style="color:var(--ny)">Obtenir Nyango</span><h2>Trois façons de l’avoir sur son téléphone</h2><p>Besoin d’aide ? <a href="https://mussima.fr/installer-nyango.html" target="_blank" rel="noopener"><b>Le guide d’installation pas à pas, Android et iPhone</b></a> — à partager par WhatsApp.</p>\n <div class="dl">\n  <div class="dl-item"><div class="ico"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.6 9.5l1.7-3a.4.4 0 00-.7-.4l-1.7 3a10.3 10.3 0 00-9.8 0l-1.7-3a.4.4 0 00-.7.4l1.7 3A9.6 9.6 0 002 17h20a9.6 9.6 0 00-4.4-7.5zM7.5 14.2a1 1 0 110-2 1 1 0 010 2zm9 0a1 1 0 110-2 1 1 0 010 2z"/></svg></div><div><h3>L’application Android</h3><p>Pour les téléphones Android. Une icône Nyango sur l’écran d’accueil, tout fonctionne sans internet. Environ 30 Mo.</p><a class="btn btn-ny" href="https://mussima.fr/telechargements/Nyango.apk" download><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.6 9.5l1.7-3a.4.4 0 00-.7-.4l-1.7 3a10.3 10.3 0 00-9.8 0l-1.7-3a.4.4 0 00-.7.4l1.7 3A9.6 9.6 0 002 17h20a9.6 9.6 0 00-4.4-7.5zM7.5 14.2a1 1 0 110-2 1 1 0 010 2zm9 0a1 1 0 110-2 1 1 0 010 2z"/></svg>Télécharger l’APK</a></div></div>\n  <div class="dl-item"><div class="ico"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm0 18.2a8.2 8.2 0 01-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1112 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 01-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 00-.7.3 3 3 0 00-.9 2.2 5.2 5.2 0 001.1 2.7 11.8 11.8 0 004.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 001.8-1.2 2.2 2.2 0 00.1-1.3c0-.1-.2-.2-.5-.3z"/></svg></div><div><h3>Le fichier à partager par WhatsApp</h3><p>Pour tous les téléphones, même sans installation. On l’envoie comme « Document » et on l’ouvre dans le navigateur. Environ 20 Mo.</p><a class="btn btn-ny-o" href="https://mussima.fr/telechargements/Nyango.html" download><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm0 18.2a8.2 8.2 0 01-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1112 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 01-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 00-.7.3 3 3 0 00-.9 2.2 5.2 5.2 0 001.1 2.7 11.8 11.8 0 004.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 001.8-1.2 2.2 2.2 0 00.1-1.3c0-.1-.2-.2-.5-.3z"/></svg>Télécharger le fichier</a></div></div>\n  <div class="dl-item"><div class="ico"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18" fill="none" stroke="currentColor" stroke-width="2"/></svg></div><div><h3>En ligne</h3><p>Pour découvrir l’appli tout de suite, avec une connexion internet.</p><a class="btn btn-ny-o" href="https://mussima.fr/nyango/app/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg>Ouvrir Nyango</a></div></div>\n </div></div>\n <div><h3>Installer l’application Android</h3><ol class="steps"><li>Téléchargez le fichier, ou recevez-le par WhatsApp comme « Document ».</li><li>Touchez le fichier puis <b>Installer</b>.</li><li>Si le téléphone bloque, touchez <b>Paramètres</b> et autorisez cette source, puis revenez et touchez <b>Installer</b>.</li><li>L’icône Nyango apparaît sur l’écran d’accueil.</li></ol>\n <h3 style="margin-top:26px">Installer Nyango sur iPhone</h3><ol class="steps"><li>Ouvrez <b>mussima.fr/nyango/app</b> dans <b>Safari</b>, ou touchez « Ouvrir Nyango » ci-contre.</li><li>Touchez le bouton <b>Partager</b>, le carré avec une flèche vers le haut, en bas de l’écran.</li><li>Faites défiler et touchez <b>Sur l’écran d’accueil</b>, puis <b>Ajouter</b>.</li><li>Ouvrez Nyango une première fois avec internet. Elle fonctionne ensuite sans réseau, et chaque audio reste disponible hors ligne après une première écoute.</li></ol><p class="mini">Le fichier APK ne fonctionne pas sur iPhone.</p>\n <p class="notice" style="margin-top:18px">Nyango ne demande aucun compte, ne collecte aucune donnée et ne contient aucune publicité. <a href="https://mussima.fr/confidentialite.html" target="_blank" rel="noopener">En savoir plus</a></p></div>\n</div></section>\n\n'
page('nyango.html', 'Nyango, ma grossesse en questions · Hormones Zen',
     'Nyango : 88 réponses audio gratuites pour les futures mamans des zones rurales d’Afrique francophone, sans internet et partageables par WhatsApp. Télécharger l’appli Android, le fichier WhatsApp ou l’ouvrir en ligne.',
     NY_MUSSIMA + f"""
<section><div class="wrap narrow">
 <span class="eyebrow" style="color:var(--ny)">Action humanitaire</span><h2>Premiers pas au Cameroun</h2>
 <p>Nyango est née d’un constat partagé par une infirmière exerçant en brousse : dans beaucoup de villages, il n’y a aucun suivi de grossesse, et les signes de danger ne sont pas reconnus à temps. L’association Hormones Zen soutient sa diffusion auprès des femmes qui en ont le plus besoin.</p>
 <ul class="tl">
  <li><span class="d">Déc. 2026</span><div><b>Phase de test.</b> Les 88 audios sont prêts en français et en anglais, et l’appli est testée gratuitement.</div></li>
  <li><span class="d">2027</span><div><b>Élargir.</b> Former des relais sur place (sages-femmes, animatrices, associations de femmes).</div></li>
 </ul>
</div></section>

<section class="alt" id="agir"><div class="wrap">
 <div class="sec-head center"><span class="eyebrow" style="color:var(--ny)">Agir avec nous</span><h2>Chacun peut aider Nyango à aller plus loin</h2></div>
 <div class="grid g3">
  <div class="card"><h3>Devenir relais</h3><p>Vous êtes sage-femme, infirmière, animatrice, membre d’une association de femmes, en Afrique ou dans la diaspora ? Recevez l’appli et transmettez-la aux futures mamans autour de vous.</p><a class="more" href="mailto:{MAIL}?subject=Devenir%20relais%20Nyango">Devenir relais →</a></div>
  <div class="card"><h3>Diffuser avec votre structure</h3><p>Centres de santé, ONG, réseaux de santé communautaire, collectivités : intégrons Nyango à vos programmes de santé maternelle.</p><a class="more" href="mailto:{MAIL}?subject=Partenariat%20Nyango">Proposer un partenariat →</a></div>
  <div class="card"><h3>Financer de nouveaux contenus</h3><p>Traductions en langues locales, nouveaux audios, formation des relais : un don ou un mécénat fait avancer le projet.</p><a class="more" href="soutenir.html">Soutenir l’association →</a></div>
 </div>
 <p class="mini center" style="margin-top:22px">Nyango est créée par Angélique Epee et diffusée par l’association Hormones Zen, uniquement en Afrique.</p>
</div></section>
""" + band('Vous voulez aider Nyango ?', 'Relais, partenaire ou donateur : écrivez-nous, nous vous répondons personnellement.', f'<a class="btn btn-g" href="mailto:{MAIL}?subject=Nyango">{ICO["mail"]}{MAIL}</a>'), body_class='ny-page')

# ---------------- Partenaires & presse
page('partenaires.html', 'Partenaires et presse · Hormones Zen',
     'Mairies, MVAC, collectivités, associations et médias : travailler avec l’association Hormones Zen.',
     f'''<section class="p-hero"><div class="wrap ph-split"><div>
 <span class="eyebrow">Collectivités et partenaires</span><h1>Agissons ensemble pour la santé des femmes</h1>
 <p class="lead">Hormones Zen travaille gratuitement avec les mairies, les MVAC, les centres sociaux, les associations et les professionnels de santé pour porter la prévention au plus près des femmes.</p>
</div>
 <figure class="photo"><img src="assets/img/ph-jeune-lectrice.webp" alt="Jeune femme voilée souriante, un livre ouvert dans les mains" width="900" height="876" style="aspect-ratio:1/1;object-position:50% 20%"></figure>
</div></section>
<section><div class="wrap">
 <div class="grid g3">
  <div class="card"><h3>Ce que nous apportons</h3><ul class="checks"><li>Des ateliers clés en main, adaptés à votre public</li><li>Une intervenante naturopathe et autrice</li><li>Des ressources gratuites pour les participantes</li></ul></div>
  <div class="card"><h3>Ce que vous apportez</h3><ul class="checks"><li>Un lieu et un créneau</li><li>Le relais auprès de vos publics</li><li>Si possible, un soutien à l’organisation</li></ul></div>
  <div class="card"><h3>Ce que nous construisons</h3><ul class="checks"><li>Des cycles d’ateliers dans la durée</li><li>Des actions lors des temps forts : journée des droits des femmes, journée mondiale de la ménopause</li><li>Des projets financés à plusieurs</li></ul></div>
 </div>
</div></section>
<section class="alt"><div class="wrap split">
 <div>
  <span class="eyebrow">Documents</span><h2>Dossier pour les mairies et les partenaires</h2>
  <p>Présentation de l’association, catalogue des ateliers, références et conditions : nous vous envoyons le dossier complet sur simple demande, avec une proposition adaptée à votre structure.</p>
  <div class="btns"><a class="btn btn-p" href="mailto:{MAIL_AT}?subject=Demande%20de%20dossier%20partenaire">{ICO["mail"]}Recevoir le dossier</a></div>
 </div>
 <div class="card">
  <h3>L’association en bref</h3>
  <dl class="kv"><dt>Forme</dt><dd>Association loi 1901</dd><dt>Siège</dt><dd>{SIEGE}</dd><dt>RNA</dt><dd>{RNA}</dd><dt>Présidente</dt><dd>Angélique Epee</dd></dl>
 </div>
</div></section>
<section id="presse"><div class="wrap narrow">
 <span class="eyebrow">Espace presse</span><h2>Journalistes et médias</h2>
 <p>Angélique Epee intervient sur la santé hormonale féminine, la ménopause, la maternité et les savoirs de soin africains. Interviews, chroniques, portraits, lives : écrivez-nous.</p>
 <dl class="kv"><dt>Contact presse</dt><dd>{mail(MAIL_PR, 'Demande presse')}</dd><dt>WhatsApp</dt><dd><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{WA_TXT}</a></dd><dt>Livres</dt><dd><a href="https://mussima.fr/livres.html" target="_blank" rel="noopener">La collection Hormones Zen</a></dd><dt>Podcast</dt><dd><a href="https://open.spotify.com/show/4NzC1UsA0jLHVyaeM6UFED" target="_blank" rel="noopener">HormonesZen sur Spotify</a></dd></dl>
</div></section>
''')

# ---------------- Soutenir
page('soutenir.html', 'Adhérer et faire un don · Hormones Zen',
     'Soutenez l’association Hormones Zen : adhésion et dons sur HelloAsso, pour des ateliers de prévention accessibles à toutes.',
     f'''<section class="p-hero"><div class="wrap ph-split"><div>
 <span class="eyebrow">Nous soutenir</span><h1>Chaque soutien ouvre un atelier de plus</h1>
 <p class="lead">L’association vit des adhésions, des dons et du soutien de ses partenaires. Les paiements se font en toute sécurité sur HelloAsso.</p>
</div>
 <figure class="photo"><img src="assets/img/ph-saut-fleurs.webp" alt="Femme qui saute de joie au-dessus d’un champ de fleurs jaunes" width="900" height="901" style="aspect-ratio:1/1;object-position:50% 40%"></figure>
</div></section>
<section><div class="wrap">
 <div class="grid g2">
  <div class="card"><h3>Adhérer à l’association</h3><p>Devenez membre de Hormones Zen : vous soutenez la prévention, vous êtes prévenue en priorité des ateliers et vous pouvez participer à la vie de l’association.</p><div class="btns">{ha_btn(HA_ADH, 'J’adhère')}</div></div>
  <div class="card"><h3>Faire un don</h3><p>Un don, même modeste, finance le matériel, les dégustations et l’accès gratuit des participantes aux ateliers.</p><div class="btns">{ha_btn(HA_DON, 'Je fais un don', 'btn btn-o')}</div></div>
 </div>
 <p style="margin-top:20px">Retrouvez l’association sur <a href="{HA_PAGE}" target="_blank" rel="noopener">sa page HelloAsso</a>.</p>
 <p class="notice" style="margin-top:12px">HelloAsso est une plateforme solidaire : elle ne prélève aucune commission sur les paiements aux associations. Lors du paiement, une contribution volontaire à HelloAsso vous est proposée : elle est facultative, et vous pouvez la mettre à zéro.</p>
</div></section>
''' + band('Une entreprise ou une fondation ?', 'Parlons d’un partenariat ou d’un mécénat pour financer un cycle d’ateliers.', f'<a class="btn btn-g" href="mailto:{MAIL}?subject=Partenariat%20ou%20m%C3%A9c%C3%A9nat">{ICO["mail"]}Nous écrire</a>'))

# ---------------- Contact
page('contact.html', 'Contact · Hormones Zen',
     'Contacter l’association Hormones Zen : organiser un atelier, devenir partenaire, presse, adhésion.',
     f'''<section class="p-hero"><div class="wrap narrow">
 <span class="eyebrow">Contact</span><h1>Écrivez-nous</h1>
 <p class="lead">Nous répondons personnellement, en général sous quelques jours.</p>
</div></section>
<section><div class="wrap">
 <div class="grid g3">
  <div class="card"><h3>Organiser un atelier</h3><p>Mairies, MVAC, centres sociaux, associations.</p><p>{mail(MAIL_AT, 'Organiser un atelier')}</p></div>
  <div class="card"><h3>Presse et médias</h3><p>Interviews, chroniques, portraits.</p><p>{mail(MAIL_PR, 'Demande presse')}</p></div>
  <div class="card"><h3>Toute autre question</h3><p>Adhésion, participation, partenariat.</p><p>{mail()}</p></div>
 </div>
 <div class="card" style="margin-top:22px"><h3>Par WhatsApp</h3><p>{WA_TXT}</p><a class="btn btn-o" href="https://wa.me/{WA}?text=Bonjour%2C%20je%20vous%20%C3%A9cris%20depuis%20le%20site%20Hormones%20Zen." target="_blank" rel="noopener">{ICO["wa"]}Écrire sur WhatsApp</a></div>
 <p class="mini" style="margin-top:18px">Siège : Association Hormones Zen, {SIEGE}</p>
</div></section>
''')

# ---------------- Mentions légales
page('mentions-legales.html', 'Mentions légales · Hormones Zen', 'Mentions légales du site hormoneszen.com.',
     f'''<section class="p-hero"><div class="wrap narrow"><h1>Mentions légales</h1></div></section>
<section><div class="wrap narrow prose">
 <h2>Éditeur du site</h2>
 <p>Association Hormones Zen, association régie par la loi du 1er juillet 1901.<br>Siège social : {SIEGE}<br>Numéro RNA : {RNA}<br>Contact : {mail()}</p>
 <h2>Directrice de la publication</h2><p>Angélique Epee, présidente de l’association.</p>
 <h2>Hébergement</h2><p>GitHub Pages, service de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>
 <h2>Propriété intellectuelle</h2><p>Les textes, logos et visuels de ce site appartiennent à l’association Hormones Zen ou à leurs auteurs. Toute reproduction sans autorisation est interdite.</p>
 <p>Certaines photos d’illustration viennent de Pexels (Anthony Shkraba, Kampus, Musstashy, Gabby K, Leyla Helvaci, Helen1, Bertelli Fotografia) et restent la propriété de leurs auteurs. Les personnes photographiées sont des modèles : elles ne sont pas liées à l’association.</p>
 <h2>Avertissement</h2><p>Les contenus de ce site et les actions de l’association sont informatifs, éducatifs et préventifs. Ils ne remplacent pas une consultation médicale.</p>
</div></section>''')

# ---------------- Confidentialité
page('confidentialite.html', 'Confidentialité · Hormones Zen', 'Politique de confidentialité du site hormoneszen.com.',
     f'''<section class="p-hero"><div class="wrap narrow"><h1>Confidentialité</h1></div></section>
<section><div class="wrap narrow prose">
 <h2>Ce que nous collectons</h2>
 <p>Ce site ne dépose aucun cookie et ne contient aucun formulaire. Lorsque vous nous écrivez par e-mail ou par WhatsApp, nous utilisons vos coordonnées uniquement pour vous répondre et, si vous le demandez, pour vous prévenir des prochains ateliers.</p>
 <h2>Adhésions et dons</h2>
 <p>Les adhésions et les dons sont traités par HelloAsso, qui nous transmet les informations nécessaires à la gestion des membres et à l’émission des reçus. Ces données ne sont jamais revendues.</p>
 <h2>Vos droits</h2>
 <p>Vous pouvez demander l’accès, la rectification ou la suppression de vos données en écrivant à {mail()}. Vous pouvez aussi saisir la CNIL (cnil.fr).</p>
</div></section>''')

print('ok')


# ---------------- agenda.html : fusionnée avec ateliers.html, simple redirection
_red = '''<!doctype html><html><head><meta charset="utf-8"><title>Agenda · Hormones Zen</title><meta name="robots" content="noindex"><link rel="canonical" href="ateliers.html#agenda"><meta http-equiv="refresh" content="0; url=ateliers.html#agenda"></head><body><a href="ateliers.html#agenda">ateliers.html</a><script>location.replace('ateliers.html'+(location.hash||'#agenda'))</script></body></html>'''
open('agenda.html', 'w', encoding='utf-8').write(_red)
