import sys, os
OUT = sys.argv[1]

def U(pid, w=900, h=None):
    s = f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=75"
    return s + (f"&h={h}" if h else "")

P = dict(
    hero1="1516734212186-a967f81ad0d7", hero2="1628009368231-7bb7cfcb0def", hero3="1500595046743-cd271d694d30",
    surgery="1551601651-2a8555f1a136", clinic="1629909613654-28e377c37b09", women_dog="1559599101-f09722fb4948",
    dr="1622253692010-333f2da6031d", vet_m3="1537368910025-700350fe46c7", staff="1531384441138-2736e62e0919", vet_f="1594824476967-48c8b964273f", vet_m="1612531386530-97286d97c2d2",
    vet_m2="1612349317150-e413f6a5b16d", beagle="1543466835-00a7907e9de1", cat_blue="1574158622682-e40e69881006",
    dog_sea="1530281700549-e82e7bf110d6", food="1589924691995-400dc9ecc119", chicken="1548550023-2bdb3c5beed7",
    puppies="1525253086316-d0c936c814f8", corgi="1597633425046-08f5110420b5", kittens="1570018144715-43110363d70a",
    two_dogs="1548199973-03cce0bbc87b", puppy_run="1576201836106-db1758fd1c97", cat_grass="1450778869180-41d0601e046e",
    husky="1605568427561-40dd23c2acea", paw="1606425271394-c3ca9aa1fc06", kitten="1595433707802-6b2626ef1c91",
    dog_grass="1594149929911-78975a43d4f5", cat_green="1514888286974-6c03e2ca1dba",
)

def I(name, cls=""):
    paths = {
      "paw": '<circle cx="11" cy="4" r="2"/><circle cx="18" cy="8" r="2"/><circle cx="20" cy="16" r="2"/><path d="M9 10a5 5 0 0 1 5 5v3.5a3.5 3.5 0 0 1-6.84 1.045Q6.52 17.48 4.46 16.84A3.5 3.5 0 0 1 5.5 10Z"/>',
      "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
      "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
      "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
      "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
      "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
      "left": '<path d="m15 18-6-6 6-6"/>',
      "right": '<path d="m9 18 6-6-6-6"/>',
      "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>',
      "check": '<circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/>',
      "ok": '<path d="M20 6 9 17l-5-5"/>',
      "x": '<path d="M18 6 6 18M6 6l12 12"/>',
      "play": '<path d="M7 4v16l13-8z" fill="currentColor"/>',
      "home": '<path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
      "kit": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2M12 11v6M9 14h6"/>',
      "syringe": '<path d="m18 2 4 4M17 7l3-3M19 9 8.7 19.3a2.4 2.4 0 0 1-3.4 0l-.6-.6a2.4 2.4 0 0 1 0-3.4L15 5M9 11l4 4M5 19l-3 3M14 4l6 6"/>',
      "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/><path d="M3.2 12h4.3l1.5-3 3 6 1.5-3h7.3"/>',
      "steth": '<path d="M4.8 2.3A.3.3 0 1 0 5 2H4a2 2 0 0 0-2 2v5a6 6 0 0 0 6 6 6 6 0 0 0 6-6V4a2 2 0 0 0-2-2h-1a.2.2 0 1 0 .3.3"/><path d="M8 15v1a6 6 0 0 0 6 6 6 6 0 0 0 6-6v-4"/><circle cx="20" cy="10" r="2"/>',
      "bone": '<path d="M17 10c.7-.7 1.69 0 2.5 0a2.5 2.5 0 1 0 0-5 .5.5 0 0 1-.5-.5 2.5 2.5 0 1 0-5 0c0 .81.7 1.8 0 2.5l-7 7c-.7.7-1.69 0-2.5 0a2.5 2.5 0 0 0 0 5c.28 0 .5.22.5.5a2.5 2.5 0 1 0 5 0c0-.81-.7-1.8 0-2.5Z"/>',
      "food": '<path d="M3 11h18a0 0 0 0 1 0 0 9 9 0 0 1-18 0 0 0 0 0 1 0 0Z"/><path d="M7 7c0-1.5 1-2 1-3.5M12 7c0-1.5 1-2 1-3.5M17 7c0-1.5 1-2 1-3.5"/>',
      "barn": '<path d="M3 21V10l9-7 9 7v11"/><path d="M3 21h18M8 21v-7h8v7M8 14l8 7M16 14l-8 7"/>',
      "mega": '<path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/>',
      "van": '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2M15 18H9M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.62L18.3 9.38a1 1 0 0 0-.78-.38H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/><path d="M8 8v4M6 10h4"/>',
      "award": '<circle cx="12" cy="8" r="6"/><path d="M15.5 13 17 22l-5-3-5 3 1.5-9"/>',
      "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
      "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
      "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
      "eye": '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
      "hand": '<path d="M11 14h2a2 2 0 1 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 16"/><path d="m7 20 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a2 2 0 0 0-2.75-2.91l-4.2 3.9"/><path d="m2 15 6 6"/>',
      "star": '<path d="m12 2 3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/>',
      "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
      "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
      "cal": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
      "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
      "send": '<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>',
      "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6"/>',
      "sparkle": '<path d="M12 2v6M12 16v6M2 12h6M16 12h6M5 5l3 3M16 16l3 3M5 19l3-3M16 8l3-3"/>',
      "fb": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
      "ig": '<rect x="2" y="2" width="20" height="20" rx="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37zM17.5 6.5h.01"/>',
      "yt": '<path d="M2.5 17a24.1 24.1 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.6 49.6 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.1 24.1 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.6 49.6 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3z"/>',
      "in": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6zM2 9h4v12H2z"/><circle cx="4" cy="4" r="2"/>',
      "tt": '<path d="M9 12a4 4 0 1 0 4 4V2a5 5 0 0 0 5 5"/>',
      "xsoc": '<path d="M4 4l16 16M20 4 4 20"/>',
      "wa": '<path fill="currentColor" stroke="none" d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.47-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.6-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48 0 1.47 1.07 2.88 1.22 3.08.15.2 2.1 3.2 5.08 4.48.71.31 1.26.49 1.7.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.18-1.41-.08-.13-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88a9.82 9.82 0 0 1 6.99 2.9 9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.43 9.88-9.88 9.88m8.41-18.3A11.81 11.81 0 0 0 12.05 0C5.5 0 .16 5.33.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.9a11.82 11.82 0 0 0-3.48-8.41"/>',
    }
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'

PHONE = "+243 000 000 000"
PHONE_TEL = "+243000000000"
EMAIL = "contact@votre-domaine.cd"

NAV = [
  ("index.html", "Accueil"), ("a-propos.html", "À propos"), ("services.html", "Services"), ("produits.html", "Produits"),
  ("equipe.html", "Équipe"), ("conseils.html", "Conseils"), ("activites.html", "Activités"),
  ("zones.html", "Zones"), ("partenariats.html", "Partenariats"), ("contact.html", "Contact"),
]

def logo():
    return f'<a href="index.html" class="logo" aria-label="JE SUIS VÉTO — accueil"><span class="logo-mark">{I("paw")}</span><span>JE SUIS <b>VÉTO</b></span></a>'

DOMAIN = "https://www.votre-domaine.cd"   # À remplacer par le vrai domaine (aussi dans pages_legales.py)
OG_IMAGE = f"{DOMAIN}/assets/img/partage.jpg?v=1"   # image créée par outils/generer-image-partage.py

def head(title, desc, active, page="index.html"):
    url = f"{DOMAIN}/{'' if page == 'index.html' else page}"
    nav = "".join(f'<a href="{h}"{" class=\"is-active\" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="JE SUIS VÉTO">
<meta property="og:locale" content="fr_FR">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:secure_url" content="{OG_IMAGE}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="JE SUIS VÉTO, vétérinaire à domicile à Kinshasa">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="theme-color" content="#1b7a4f">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v=52">
</head>
<body>
<a class="skip-link" href="#contenu">Aller au contenu</a>
<div class="topbar">
  <div class="container">
    <ul class="tb-left">
      <li>{I("pin")} Kinshasa, RDC</li>
      <li>{I("clock")} Lun – Sam : 8h – 18h</li>
      <li>{I("van")} Soins à domicile et sur site d'élevage</li>
    </ul>
    <ul>
      <li>{I("phone")} <a href="tel:{PHONE_TEL}">{PHONE}</a></li>
      <li>{I("mail")} <a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul>
  </div>
</div>
<header class="header">
  <div class="container">
    {logo()}
    <div class="nav-backdrop" aria-hidden="true"></div>
    <nav class="nav" id="menu" aria-label="Menu principal"><div class="nav-head">{logo()}<button class="nav-close" type="button" aria-label="Fermer le menu">{I("x")}</button></div>{nav}<div class="nav-extra">
      <a href="rendez-vous.html" class="btn btn--primary nav-cta">Prendre rendez-vous</a>
      <div class="nav-contact">
        <a href="tel:{PHONE_TEL}">{I("phone")}<span>Appeler</span></a>
        <a data-wa>{I("wa")}<span>WhatsApp</span></a>
      </div>
      <p class="nav-hours">{I("clock")} Lun – Sam : 8h – 18h</p>
    </div></nav>
    <div class="header-cta">
      <a href="rendez-vous.html" class="btn btn--primary">{I("cal")} Prendre rendez-vous</a>
      <button class="nav-toggle" aria-controls="menu" aria-expanded="false" aria-label="Ouvrir le menu"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<main id="contenu">
'''

def foot():
    return f'''</main>
<section class="cta-band">
  <div class="container">
    <div>
      <h2>Votre animal a besoin de soins ?</h2>
      <p>Nous venons jusqu'à vous, à domicile ou sur votre site d'élevage.</p>
    </div>
    <div class="actions">
      <a href="rendez-vous.html" class="btn btn--white">{I("cal")} Demander une intervention</a>
      <a data-wa class="btn btn--wa">{I("wa")} WhatsApp</a>
    </div>
  </div>
</section>
<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        {logo()}
        <p>Cabinet vétérinaire ambulant à Kinshasa. Des soins professionnels pour vos animaux de compagnie et d'élevage, là où ils vivent.</p>
        <div class="socials">
          <a href="#" aria-label="Facebook">{I("fb")}</a>
          <a href="#" aria-label="Instagram">{I("ig")}</a>
          <a href="#" aria-label="TikTok">{I("tt")}</a>
          <a href="#" aria-label="YouTube">{I("yt")}</a>
        </div>
      </div>
      <div>
        <h4>Navigation</h4>
        <ul>
          <li><a href="a-propos.html">À propos</a></li>
          <li><a href="services.html">Nos services</a></li>
          <li><a href="produits.html">Nos produits</a></li>
          <li><a href="equipe.html">Notre équipe</a></li>
          <li><a href="activites.html">Nos activités</a></li>
          <li><a href="partenariats.html">Partenariats</a></li>
        </ul>
      </div>
      <div>
        <h4>Utile</h4>
        <ul>
          <li><a href="rendez-vous.html">Prendre rendez-vous</a></li>
          <li><a href="conseils.html">Conseils et actualités</a></li>
          <li><a href="zones.html">Zones d'intervention</a></li>
          <li><a href="faq.html">Questions fréquentes</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Nous joindre</h4>
        <ul class="footer-contact">
          <li>{I("phone")} <a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li>{I("wa")} <a data-wa>WhatsApp</a></li>
          <li>{I("mail")} <a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{I("pin")} Kinshasa, République démocratique du Congo</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> JE SUIS VÉTO. Tous droits réservés.</span>
      <nav class="footer-legal" aria-label="Informations légales">
        <a href="mentions-legales.html">Mentions légales</a>
        <a href="cgu.html">CGU</a>
        <a href="conditions-intervention.html">Conditions d'intervention</a>
        <a href="conditions-vente.html">Conditions de vente</a>
        <a href="confidentialite.html">Confidentialité</a>
        <a href="cookies.html">Cookies</a>
        <button type="button" class="link-btn" data-cookie-open>Gérer les cookies</button>
        <a href="plan-du-site.html">Plan du site</a>
      </nav>
    </div>
  </div>
</footer>
<div class="cookie-banner" role="dialog" aria-labelledby="cookie-title" hidden>
  <p class="cookie-title" id="cookie-title">{I("shield")} Vos choix sur les cookies</p>
  <p>Nous n'utilisons ni publicité ni mesure d'audience. Certains contenus tiers, comme la carte OpenStreetMap, ne s'affichent qu'avec votre accord. <a href="cookies.html">En savoir plus</a></p>
  <div class="cookie-prefs" hidden>
    <label class="cookie-opt"><input type="checkbox" checked disabled> <span><strong>Nécessaires</strong><br>Mémorisent vos choix. Toujours actifs.</span></label>
    <label class="cookie-opt"><input type="checkbox" data-cookie-cat="cartes"> <span><strong>Cartes interactives</strong><br>Affichage des cartes OpenStreetMap.</span></label>
  </div>
  <div class="cookie-actions">
    <button type="button" class="btn btn--ghost" data-cookie="refuse">Tout refuser</button>
    <button type="button" class="btn btn--ghost" data-cookie="custom">Personnaliser</button>
    <button type="button" class="btn btn--ghost" data-cookie="save" hidden>Enregistrer</button>
    <button type="button" class="btn btn--primary" data-cookie="accept">Tout accepter</button>
  </div>
</div>
<a data-wa class="wa-float" aria-label="Nous écrire sur WhatsApp">{I("wa")}</a>
<script src="assets/js/main.js?v=34" defer></script>
</body>
</html>
'''

def page_hero(title, text, img, crumb):
    return f'''<section class="page-hero">
  <img src="{U(img, 1600)}" alt="">
  <div class="container">
    <div class="breadcrumb"><a href="index.html">Accueil</a> / {crumb}</div>
    <h1>{title}</h1>
    <p>{text}</p>
  </div>
</section>
'''

def embed(src, title, height=420, cls=""):
    return f'''<div class="embed {cls}" data-embed="cartes" style="--h:{height}px">
  <iframe class="map-frame" title="{title}" loading="lazy" data-src="{src}"></iframe>
  <div class="embed-placeholder">
    {I("pin")}
    <p><strong>Carte interactive</strong><br>Cette carte est fournie par OpenStreetMap. Elle ne s'affiche qu'avec votre accord.</p>
    <button type="button" class="btn btn--primary" data-consent-enable="cartes">Afficher la carte</button>
    <a href="cookies.html">En savoir plus</a>
  </div>
</div>'''

def write(name, title, desc, body):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        active = {"article.html": "conseils.html", "fondateur.html": "equipe.html"}.get(name, name)
        f.write(head(title, desc, active, name) + body + foot())

# ------------------------------------------------------------------ données
SERVICES = [
  ("home", "Consultations à domicile", "Un vétérinaire se déplace chez vous pour examiner, diagnostiquer et soigner votre animal dans son environnement, sans stress de transport.", "Chiens, chats, NAC"),
  ("syringe", "Vaccination et prévention", "Programmes de vaccination, déparasitage et prévention des maladies courantes, adaptés à l'espèce, à l'âge et au mode de vie.", "Animaux de compagnie et d'élevage"),
  ("steth", "Soins et suivi sanitaire", "Soins courants, petites plaies, suivi après traitement et contrôles réguliers pour garder vos animaux en bonne santé.", "Particuliers et éleveurs"),
  ("bone", "Dressage et éducation", "Séances d'éducation et de dressage pour une relation sereine : obéissance de base, propreté, sociabilisation, comportements gênants.", "Chiens de tous âges"),
  ("food", "Alimentation, hygiène et bien-être", "Conseils personnalisés sur la ration, l'hygiène de vie, l'habitat et le bien-être de vos animaux.", "Tous publics"),
  ("barn", "Éleveurs et professionnels", "Visites sur site, suivi sanitaire des troupeaux et basses-cours, biosécurité et campagnes de sensibilisation.", "Fermes, élevages, institutions"),
]
TEAM = [
  (P["dr"], "Dr Dewey MUKAMBA", "Fondateur — Médecin vétérinaire", "Promoteur de JE SUIS VÉTO, il porte la vision d'un service vétérinaire mobile, accessible et professionnel à Kinshasa.", "Médecine vétérinaire générale"),
  (P["vet_f"], "Nom à compléter", "Vétérinaire", "Biographie courte à fournir et valider par le client.", "Spécialité à préciser"),
  (P["vet_m"], "Nom à compléter", "Éducateur canin", "Biographie courte à fournir et valider par le client.", "Dressage et comportement"),
  (P["vet_m2"], "Nom à compléter", "Assistant vétérinaire", "Biographie courte à fournir et valider par le client.", "Soins et suivi"),
  (P["vet_m3"], "Nom à compléter", "Vétérinaire — élevages", "Biographie courte à fournir et valider par le client.", "Santé du bétail"),
  (P["staff"], "Nom à compléter", "Responsable produits et commandes", "Biographie courte à fournir et valider par le client.", "Conseil et commandes"),
]
ARTICLES = [
  ("vaccination-chien", P["beagle"], "chiens", "Chiens", "Pourquoi vacciner son chien chaque année ?", "Les vaccins protègent votre chien contre des maladies graves et parfois mortelles. Voici le calendrier à connaître.", "12 nov. 2026"),
  ("vermifuger-chat", P["cat_blue"], "chats", "Chats", "Vermifuger son chat : à quelle fréquence ?", "Même un chat qui ne sort pas peut avoir des vers. Les bons réflexes pour le protéger toute l'année.", "5 nov. 2026"),
  ("chaleur", P["dog_sea"], "chiens", "Chiens", "Fortes chaleurs : protéger son animal", "Eau fraîche, ombre, horaires de promenade… Les gestes simples pour éviter le coup de chaleur.", "28 oct. 2026"),
  ("alimentation", P["food"], "alimentation", "Alimentation", "Bien nourrir son animal au quotidien", "Quantités, aliments interdits, eau : les bases d'une alimentation équilibrée pour chiens et chats.", "20 oct. 2026"),
  ("biosecurite-volaille", P["chicken"], "elevage", "Élevage", "Biosécurité : protéger sa basse-cour", "Hygiène, quarantaine, contrôle des visites : les mesures qui limitent l'entrée des maladies dans l'élevage.", "14 oct. 2026"),
  ("education-chiot", P["puppies"], "education", "Éducation", "Éduquer son chiot : les premières semaines", "Propreté, rappel, socialisation : comment poser de bonnes bases dès l'arrivée du chiot.", "7 oct. 2026"),
]
COMMUNES_OK = ["Gombe", "Ngaliema", "Limete", "Lingwala", "Kintambo", "Barumbu", "Kinshasa", "Kasa-Vubu", "Bandalungwa", "Kalamu", "Lemba", "Mont-Ngafula"]
COMMUNES_REQ = ["Bumbu", "Kimbanseke", "Kisenso", "Makala", "Maluku", "Masina", "Matete", "Ndjili", "Ngaba", "Ngiri-Ngiri", "Nsele", "Selembao"]
# Les 24 communes de Kinshasa, regroupées par district
DISTRICTS = [
  ("Lukunga", ["Barumbu", "Gombe", "Kinshasa", "Kintambo", "Lingwala", "Mont-Ngafula", "Ngaliema"]),
  ("Funa", ["Bandalungwa", "Bumbu", "Kalamu", "Kasa-Vubu", "Makala", "Ngiri-Ngiri", "Selembao"]),
  ("Mont-Amba", ["Kisenso", "Lemba", "Limete", "Matete", "Ngaba"]),
  ("Tshangu", ["Kimbanseke", "Maluku", "Masina", "Ndjili", "Nsele"]),
]

def zone_finder(uid):
    """Bloc « Trouver ma commune » : recherche avec suggestions, onglets par district,
    communes cliquables et réponse immédiate."""
    tabs = f'<button type="button" class="zf-tab is-active" data-district="all" aria-pressed="true">Toutes <small>{len(COMMUNES_OK) + len(COMMUNES_REQ)}</small></button>'
    chips = ""
    for name, communes in DISTRICTS:
        n_ok = sum(c in COMMUNES_OK for c in communes)
        tabs += f'<button type="button" class="zf-tab" data-district="{name}" aria-pressed="false">{name} <small>{n_ok}/{len(communes)}</small></button>'
        for c in communes:
            st = "ok" if c in COMMUNES_OK else "req"
            chips += f'<button type="button" class="zf-chip is-{st}" data-commune="{c}" data-status="{st}" data-district="{name}">{I("pin")}<span>{c}</span></button>'
    return f'''<div class="zf" data-zone-finder>
  <div class="zf-search">
    <p class="zf-kicker">Trouver ma commune</p>
    <p class="zf-help">Tapez le nom de votre commune ou cliquez dessus dans la liste.</p>
    <div class="zf-field">
      {I("search")}
      <label for="{uid}" class="sr-only">Nom de votre commune</label>
      <input id="{uid}" type="text" autocomplete="off" spellcheck="false" placeholder="Ex. Gombe, Limete, Masina…"
             role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="{uid}-list">
      <button type="button" class="zf-clear" aria-label="Effacer" hidden>{I("x")}</button>
      <ul class="zf-suggest" id="{uid}-list" role="listbox" hidden></ul>
    </div>
    <div class="zf-result" aria-live="polite">
      <div class="zf-empty">{I("pin")}<p>Le résultat s'affichera ici.</p></div>
    </div>
  </div>
  <div class="zf-list">
    <div class="zf-tabs" role="group" aria-label="Filtrer par district">{tabs}</div>
    <div class="zf-legend"><span><i class="ok"></i> Desservie régulièrement</span><span><i class="req"></i> Non desservie (sur demande)</span></div>
    <div class="zf-chips">{chips}</div>
  </div>
</div>'''

SERVICE_IMGS = ["hero1", "beagle", "hero2", "corgi", "food", "hero3"]
SERVICE_SHORT = [
  "Un vétérinaire vient examiner et soigner votre animal chez vous, sans le stress du transport.",
  "Vaccins, déparasitage et prévention adaptés à l'espèce, à l'âge et au mode de vie.",
  "Soins courants, petites plaies et contrôles réguliers après traitement.",
  "Obéissance, propreté et sociabilisation pour une relation sereine avec votre chien.",
  "Conseils sur la ration, l'hygiène et l'habitat pour le bien-être de vos animaux.",
  "Visites sur site, suivi des troupeaux et basses-cours, biosécurité.",
]
SERVICE_META = [
  (["Chiens", "Chats"], "Particuliers", "À domicile · Sur rendez-vous"),
  (["Compagnie", "Élevage"], "Prévention", "À domicile ou sur site"),
  (["Soins", "Suivi"], "Suivi", "Contrôles réguliers"),
  (["Chiens", "Tous âges"], "Éducation", "Séances à domicile"),
  (["Nutrition", "Hygiène"], "Conseil", "Pour tous les animaux"),
  (["Fermes", "Élevages"], "Professionnels", "Sur site d'élevage"),
]

def service_photo_cards():
    from urllib.parse import quote
    out = ""
    for i, ((ic, t, d, pub), img, short, (tags, badge, meta)) in enumerate(zip(SERVICES, SERVICE_IMGS, SERVICE_SHORT, SERVICE_META)):
        tags_html = "".join(f'<span class="svc-chip">{x}</span>' for x in tags)
        out += f'''<article class="svc-card reveal">
  <a href="services.html#service-{i+1}" class="svc-media" aria-label="{t}">
    <img src="{U(P[img], 700)}" alt="" loading="lazy">
    <div class="svc-chips">{tags_html}</div>
    <span class="svc-chip svc-chip--icon">{I(ic)}</span>
  </a>
  <div class="svc-body">
    <div class="svc-head">
      <h3><a href="services.html#service-{i+1}">{t}</a></h3>
      <span class="svc-badge">{badge}</span>
    </div>
    <p class="svc-meta">{meta}</p>
    <p class="svc-desc">{short}</p>
    <div class="svc-foot">
      <span class="svc-price">Sur rendez-vous</span>
      <a href="rendez-vous.html?service={quote(t)}" class="svc-book">Réserver <span class="svc-book-arrow">{I("arrow")}</span></a>
    </div>
  </div>
</article>'''
    return out

def team_carousel():
    cards = ""
    for i, (img, name, role, bio, spec) in enumerate(TEAM):
        cards += f'''<figure class="tc-card" data-index="{i}">
  <div class="tc-photo">
    <img src="{U(img, 500)}" alt="Photo de {name} (à remplacer)" loading="lazy">
    <div class="tc-social">
      <a href="#" aria-label="Facebook de {name}" tabindex="-1">{I("fb")}</a>
      <a href="#" aria-label="LinkedIn de {name}" tabindex="-1">{I("in")}</a>
      <a href="#" aria-label="Instagram de {name}" tabindex="-1">{I("ig")}</a>
    </div>
  </div>
  <figcaption><strong>{name}</strong><span>{role}</span></figcaption>
</figure>'''
    return f'''<div class="team-carousel" data-team-carousel aria-roledescription="carrousel" aria-label="Membres de l'équipe">
  <div class="tc-track">{cards}</div>
  <button type="button" class="tc-arrow tc-arrow--prev" aria-label="Membre précédent">{I("left")}</button>
  <button type="button" class="tc-arrow tc-arrow--next" aria-label="Membre suivant">{I("right")}</button>
</div>'''

def ph(t):
    """Emplacement visible d'une information à fournir par le client."""
    return f'<span class="ph">[À compléter : {t}]</span>'

def team_cards(members):
    out = ""
    for img, name, role, bio, spec in members:
        out += f'''<article class="member-card reveal">
  <div class="member-photo"><img src="{U(img, 600)}" alt="Photo de {name} (à remplacer)" loading="lazy"></div>
  <div class="member-body">
    <h3>{name}</h3>
    <p class="member-role">{role}</p>
    <p class="member-bio">{bio}</p>
    <div class="member-foot">
      <span class="member-spec">{spec}</span>
      <span class="member-social">
        <a href="#" aria-label="LinkedIn de {name}">{I("in")}</a>
        <a href="#" aria-label="Facebook de {name}">{I("fb")}</a>
      </span>
    </div>
  </div>
</article>'''
    return out

READ_TIME = {"vaccination-chien": 4, "vermifuger-chat": 3, "chaleur": 3, "alimentation": 5, "biosecurite-volaille": 4, "education-chiot": 5}

def article_cards(items):
    out = ""
    for slug, img, cat, catl, t, ex, date in items:
        t = t.replace(" ?", "&nbsp;?").replace(" :", "&nbsp;:")
        out += f'''<article class="art-card reveal" data-cat="{cat}">
  <div class="art-media">
    <img src="{U(img, 700)}" alt="" loading="lazy">
    <span class="art-cat">{catl}</span>
    <span class="art-news">Actualités</span>
  </div>
  <div class="art-body">
    <p class="art-meta"><time>{date}</time><span aria-hidden="true">·</span><span>{READ_TIME.get(slug, 4)} min de lecture</span></p>
    <h3><a href="article.html" class="art-link">{t}</a></h3>
    <p class="art-excerpt">{ex}</p>
    <div class="art-foot">
      <span class="art-author"><span class="art-avatar">{I("paw")}</span>Équipe JE SUIS VÉTO</span>
      <span class="art-read" aria-hidden="true">Lire <span class="art-read-icon">{I("arrow")}</span></span>
    </div>
  </div>
</article>'''
    return out

# ------------------------------------------------------------------ ACCUEIL
slides = [
  (P["hero1"], "Vétérinaire à domicile à Kinshasa", "JE SUIS VÉTO, le cabinet vétérinaire ambulant de Kinshasa. Consultations, vaccins et suivi de vos animaux, à domicile."),
  (P["hero2"], "Consultations et vaccins à domicile", "Votre animal est examiné chez lui, dans son environnement. Vous gagnez du temps, il reste serein."),
  (P["hero3"], "Suivi sanitaire des élevages", "Suivi sanitaire, vaccination et conseils directement sur votre site d'élevage."),
]
hero = '<section class="hero" aria-roledescription="carrousel" aria-label="Présentation">'
for i, (img, t, p) in enumerate(slides):
    tag = "h1" if i == 0 else "h2"
    hero += f'''<div class="hero-slide{" is-active" if i == 0 else ""}">
  <img src="{U(img, 1800)}" alt="" {"fetchpriority=\"high\"" if i == 0 else "loading=\"lazy\""}>
  <div class="container"><div class="hero-content">
    <{tag}>{t}</{tag}>
    <p>{p}</p>
    <div class="hero-actions">
      <a href="rendez-vous.html" class="btn btn--white">Prendre rendez-vous {I("arrow")}</a>
      <a href="services.html" class="btn btn--outline">Nos services</a>
    </div>
  </div></div>
</div>'''
hero += f'''<button class="hero-arrow hero-arrow--prev" aria-label="Diapositive précédente">{I("left")}</button>
<button class="hero-arrow hero-arrow--next" aria-label="Diapositive suivante">{I("right")}</button>
<div class="hero-dots"></div>
</section>'''

features = [
  ("van", "Soins à domicile", "Nous nous déplaçons chez vous ou sur votre élevage, partout dans nos zones."),
  ("bone", "Dressage & éducation", "Des séances pour un chien équilibré, obéissant et bien dans sa peau."),
  ("phone", "Joignable facilement", "Téléphone, WhatsApp ou formulaire : demandez une intervention en 2 minutes."),
  ("award", "Des professionnels", "Une équipe vétérinaire qualifiée, à l'écoute et engagée pour vos animaux."),
]
feat_html = "".join(f'''<div class="feature reveal">
  <div class="feature-icon">{I(ic)}</div>
  <h3>{t}</h3><p>{d}</p>
  <a href="services.html" class="link-more">En savoir plus {I("arrow")}</a>
</div>''' for ic, t, d in features)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages_produits
PROD_CTX = dict(I=I, P=P, write=write, page_hero=page_hero)
prod_home = pages_produits.home_section(PROD_CTX)

home = hero + f'''
<section class="section">
  <div class="container"><div class="features">{feat_html}</div></div>
</section>

<section class="split" data-tabs>
  <div class="split-media">
    <img src="{U(P['surgery'], 1100)}" alt="Vétérinaires en intervention" loading="lazy">
    <a href="activites.html" class="play-btn" aria-label="Voir nos activités">{I("play")}</a>
  </div>
  <div class="split-panel">
    <div class="split-tabs" role="tablist" aria-label="En savoir plus sur JE SUIS VÉTO">
      <button type="button" class="is-active" role="tab" aria-selected="true"><span class="n">01</span> Pourquoi nous</button>
      <button type="button" role="tab" aria-selected="false"><span class="n">02</span> Notre mission</button>
      <button type="button" role="tab" aria-selected="false"><span class="n">03</span> Notre vision</button>
    </div>
    <span class="split-deco split-deco--1">{I("sparkle")}</span>
    <span class="split-deco split-deco--2">{I("bone")}</span>
    <div class="split-tab is-active" role="tabpanel">
      <h2>Pourquoi choisir <span class="hl">JE&nbsp;SUIS&nbsp;VÉTO&nbsp;?</span></h2>
      <p>À Kinshasa, se déplacer avec un animal malade est souvent difficile. JE SUIS VÉTO renverse la logique : c'est le vétérinaire qui vient à vous, avec le matériel nécessaire.</p>
      <a href="a-propos.html" class="btn btn--white">Notre histoire</a>
    </div>
    <div class="split-tab" role="tabpanel">
      <h2>Notre <span class="hl">mission</span></h2>
      <p>Rendre les soins vétérinaires accessibles à tous les propriétaires d'animaux et éleveurs, avec professionnalisme, proximité et bienveillance.</p>
      <a href="a-propos.html" class="btn btn--white">En savoir plus</a>
    </div>
    <div class="split-tab" role="tabpanel">
      <h2>Notre <span class="hl">vision</span></h2>
      <p>Devenir la référence des soins vétérinaires de proximité en RDC, en commençant par Kinshasa puis en étendant notre réseau à d'autres villes.</p>
      <a href="a-propos.html" class="btn btn--white">Découvrir</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal">
      <h2>Nos services</h2>
      <p>Animaux de compagnie ou d'élevage : nous adaptons chaque intervention à vos besoins.</p>
    </div>
    <div class="svc-grid">{service_photo_cards()}</div>
    <div class="text-center mt-2"><a href="services.html" class="btn btn--ghost">Tous nos services</a></div>
  </div>
</section>

{prod_home}
<section class="section section--soft">
  <div class="container">
    <div class="section-head reveal">
      <h2>Comment se passe une intervention</h2>
    </div>
    <div class="steps">
      <div class="step reveal"><div class="step-num">1</div><h3>Vous faites la demande</h3><p>Par formulaire, téléphone ou WhatsApp.</p></div>
      <div class="step reveal"><div class="step-num">2</div><h3>Nous vous rappelons</h3><p>Pour comprendre le besoin et confirmer la disponibilité.</p></div>
      <div class="step reveal"><div class="step-num">3</div><h3>Nous venons à vous</h3><p>À domicile ou sur votre site d'élevage, au créneau convenu.</p></div>
      <div class="step reveal"><div class="step-num">4</div><h3>Nous assurons le suivi</h3><p>Conseils, rappels et accompagnement après l'intervention.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal">
      <h2>Notre équipe</h2>
      <p>Des vétérinaires et éducateurs engagés pour la santé et le bien-être de vos animaux.</p>
    </div>
    {team_carousel()}
    <div class="text-center mt-2"><a href="equipe.html" class="btn btn--ghost">Voir toute l'équipe</a></div>
  </div>
</section>

<section class="section section--soft">
  <div class="container">
    <div class="section-head reveal">
      <h2>Conseils et actualités</h2>
      <p>Les conseils pratiques de notre équipe vétérinaire et les dernières nouvelles de JE SUIS VÉTO.</p>
    </div>
    <div class="grid grid-3">{article_cards(ARTICLES[:3])}</div>
    <div class="text-center mt-2"><a href="conseils.html" class="btn btn--ghost">Tous les articles</a></div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal">
      <h2>Nos zones d'intervention à Kinshasa</h2>
      <p>Nos équipes se déplacent à domicile et sur les sites d'élevage. Vérifiez en quelques secondes si nous venons chez vous.</p>
      <div class="zf-stats">
        <span><i class="ok"></i><strong>{len(COMMUNES_OK)}</strong> communes desservies</span>
        <span><i class="req"></i><strong>{len(COMMUNES_REQ)}</strong> non desservies</span>
      </div>
    </div>
    <div class="reveal">{zone_finder("zf-home")}</div>
    <div class="text-center mt-2"><a href="zones.html" class="btn btn--ghost">Voir la carte des zones</a></div>
  </div>
</section>

'''
write("index.html", "JE SUIS VÉTO — Cabinet vétérinaire ambulant à Kinshasa",
      "Soins vétérinaires à domicile et sur site d'élevage à Kinshasa : consultations, vaccination, suivi sanitaire, dressage. Demandez une intervention en ligne.", home)

# ------------------------------------------------------------------ À PROPOS
about = page_hero("À propos de JE SUIS VÉTO", "Un cabinet vétérinaire ambulant né d'une conviction : chaque animal mérite des soins de qualité, où qu'il se trouve.", P["clinic"], "À propos") + f'''
<section class="section">
  <div class="container two-col">
    <div class="reveal">
      <h2>Notre histoire</h2>
      <p>JE SUIS VÉTO est né d'un constat simple : à Kinshasa, de nombreux propriétaires d'animaux et éleveurs renoncent aux soins vétérinaires à cause de la distance, des embouteillages ou de la difficulté à transporter un animal.</p>
      <p>Plutôt que d'attendre que les animaux viennent au cabinet, nous avons choisi d'aller vers eux. Nos vétérinaires se déplacent à domicile et sur les sites d'élevage, avec le matériel nécessaire pour examiner, soigner, vacciner et conseiller.</p>
    </div>
    <img class="rounded-img reveal" src="{U(P['hero2'], 900)}" alt="Vétérinaire examinant un chat" loading="lazy">
  </div>
</section>

<section class="section section--soft">
  <div class="container two-col two-col--rev">
    <div class="reveal">
      <h2>Le fondateur : Dr Dewey MUKAMBA</h2>
      <p>Médecin vétérinaire et fondateur de JE SUIS VÉTO, le Docteur Dewey MUKAMBA a créé ce cabinet ambulant pour rapprocher les soins vétérinaires des familles et des éleveurs de Kinshasa.</p>
      <ul class="check-list">
        <li>{I("check")} Formation et diplômes : <em>à compléter</em></li>
        <li>{I("check")} Expérience professionnelle : <em>à compléter</em></li>
        <li>{I("check")} Domaines d'expertise : <em>à compléter</em></li>
      </ul>
      <a href="fondateur.html" class="btn btn--primary">Lire sa biographie</a>
    </div>
    <img class="rounded-img reveal" src="{U(P['dr'], 900)}" alt="Photo du Dr Dewey MUKAMBA (à remplacer)" loading="lazy">
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal"><h2>Mission, vision et valeurs</h2><p>Ce qui guide chacune de nos interventions, à Kinshasa et demain ailleurs en RDC.</p></div>
    <div class="mv-top">
      <article class="mv-mission reveal">
        <img src="{U(P['hero1'], 900)}" alt="" loading="lazy">
        <div class="mv-mission-body">
          <span class="mv-label">{I("target")} Notre mission</span>
          <p class="mv-statement">Rendre les soins vétérinaires accessibles à tous, en nous déplaçant vers les animaux, avec professionnalisme et bienveillance.</p>
        </div>
      </article>
      <div class="mv-side">
        <article class="mv-card reveal">
          <span class="mv-label">{I("eye")} Notre vision</span>
          <p>Devenir la référence des soins vétérinaires de proximité en RDC et étendre notre modèle à d'autres villes du pays.</p>
        </article>
        <article class="mv-card reveal">
          <span class="mv-label">{I("heart")} Notre engagement</span>
          <p>Contribuer à la santé animale, à la sécurité des élevages et à la prévention des maladies transmissibles.</p>
        </article>
      </div>
    </div>
    <h3 class="mv-values-title reveal">Nos valeurs</h3>
    <div class="features">
      <div class="feature reveal">
        <div class="feature-icon">{I("shield")}</div>
        <h3>Professionnalisme</h3><p>Des actes rigoureux et des conseils fiables, à chaque visite.</p>
      </div>
      <div class="feature reveal">
        <div class="feature-icon">{I("pin")}</div>
        <h3>Proximité</h3><p>Nous venons là où vivent vos animaux, à domicile ou à la ferme.</p>
      </div>
      <div class="feature reveal">
        <div class="feature-icon">{I("hand")}</div>
        <h3>Bienveillance</h3><p>Le respect de l'animal et de son propriétaire avant tout.</p>
      </div>
      <div class="feature reveal">
        <div class="feature-icon">{I("leaf")}</div>
        <h3>Prévention</h3><p>Mieux vaut prévenir que guérir : vaccins, suivi et conseils.</p>
      </div>
    </div>
  </div>
</section>

<section class="section" style="background:var(--green-800)">
  <div class="container">
    <div class="section-head reveal" style="margin-bottom:40px">
      <h2 style="color:#fff">Comment fonctionne notre service mobile</h2>
      <p style="color:rgba(255,255,255,.85)">Une équipe mobile équipée, des tournées organisées par commune et une perspective d'expansion à l'échelle de la RDC.</p>
    </div>
    <div class="stats">
      <div class="stat reveal"><strong>24</strong><span>communes à Kinshasa</span></div>
      <div class="stat reveal"><strong>6</strong><span>services proposés</span></div>
      <div class="stat reveal"><strong>7j/7</strong><span>demandes reçues en ligne</span></div>
      <div class="stat reveal"><strong>100 %</strong><span>soins sur place</span></div>
    </div>
  </div>
</section>
'''
write("a-propos.html", "À propos — JE SUIS VÉTO", "Histoire, mission, vision et valeurs de JE SUIS VÉTO, cabinet vétérinaire ambulant fondé par le Dr Dewey MUKAMBA à Kinshasa.", about)

# ------------------------------------------------------------------ SERVICES
svc_detail = ""
imgs = [P["hero1"], P["beagle"], P["hero2"], P["corgi"], P["food"], P["hero3"]]
for i, ((ic, t, d, pub), img) in enumerate(zip(SERVICES, imgs)):
    svc_detail += f'''<div id="service-{i+1}" class="two-col{' two-col--rev' if i % 2 else ''}" style="margin-bottom:70px;scroll-margin-top:100px">
  <div class="reveal">
    <h2>{t}</h2>
    <p>{d}</p>
    <ul class="check-list">
      <li>{I("check")} Pour qui : {pub}</li>
      <li>{I("check")} Intervention à domicile ou sur site</li>
      <li>{I("check")} Conseils et suivi après la visite</li>
    </ul>
    <a href="rendez-vous.html" class="btn btn--primary">Demander ce service {I("arrow")}</a>
  </div>
  <img class="rounded-img reveal" src="{U(img, 900)}" alt="" loading="lazy">
</div>'''
services = page_hero("Nos services", "Consultations, vaccination, soins, dressage et accompagnement des éleveurs : tout se passe chez vous.", P["hero1"], "Nos services") + f'''
<section class="section">
  <div class="container">
    <div class="svc-grid svc-grid--stack">{service_photo_cards()}</div>
  </div>
</section>
<section class="section section--soft">
  <div class="container">{svc_detail}
    <div class="notice reveal">{I("info")}<div><strong>Tarifs et conditions :</strong> les tarifs dépendent du service, du nombre d'animaux et de la distance. Ils vous sont communiqués lors de notre appel de confirmation.</div></div>
  </div>
</section>
'''
write("services.html", "Nos services — JE SUIS VÉTO", "Consultations à domicile, vaccination, soins, dressage, conseils en alimentation et accompagnement des éleveurs à Kinshasa.", services)

# ------------------------------------------------------------------ RENDEZ-VOUS
opts = lambda xs: "".join(f'<option>{x}</option>' for x in xs)
rdv = page_hero("Prendre rendez-vous", "Remplissez ce formulaire : notre équipe vous rappelle pour confirmer l'intervention.", P["hero2"], "Prendre rendez-vous") + f'''
<section class="section section--soft">
  <div class="container" style="max-width:880px">
    <div class="notice">{I("info")}<div><strong>Bon à savoir :</strong> l'envoi de ce formulaire ne vaut pas rendez-vous confirmé. Notre équipe vous contacte pour confirmer la date et l'heure. <strong>En cas d'urgence</strong>, appelez-nous directement au <a href="tel:{PHONE_TEL}">{PHONE}</a>. Voir aussi nos <a href="conditions-intervention.html">conditions d'intervention</a>.</div></div>
    <div class="form-card">
      <form data-form="rendez-vous" data-success="#rdv-ok" novalidate>
        <fieldset>
          <legend><span class="n">1</span> Vos coordonnées</legend>
          <div class="form-grid">
            <div class="full"><label for="nom">Nom complet <span class="req">*</span></label><input id="nom" name="nom" data-label="Nom" autocomplete="name" required><p class="field-error" data-error-for="nom"></p></div>
            <div><label for="tel">Téléphone / WhatsApp <span class="req">*</span></label><input id="tel" name="telephone" data-label="Téléphone" type="tel" autocomplete="tel" placeholder="+243 …" required data-msg="Indiquez un numéro valide."><p class="field-error" data-error-for="telephone"></p></div>
            <div><label for="email">E-mail <span class="opt">(facultatif)</span></label><input id="email" name="email" data-label="E-mail" type="email" autocomplete="email"></div>
          </div>
        </fieldset>
        <fieldset>
          <legend><span class="n">2</span> Votre animal</legend>
          <div class="form-grid">
            <div><label for="type">Type d'animal <span class="req">*</span></label><select id="type" name="animal" data-label="Animal" required><option value="">Choisir…</option>{opts(["Chien","Chat","Volaille","Bovin","Caprin / ovin","Porcin","Lapin","Autre"])}</select><p class="field-error" data-error-for="animal"></p></div>
            <div><label for="nom-animal">Nom de l'animal <span class="opt">(facultatif)</span></label><input id="nom-animal" name="nom_animal" data-label="Nom de l'animal"></div>
            <div><label for="age">Âge approximatif</label><input id="age" name="age" data-label="Âge" placeholder="Ex. 2 ans, 6 mois"></div>
            <div><label for="nb">Nombre d'animaux</label><input id="nb" name="nombre" data-label="Nombre d'animaux" type="number" min="1" value="1"></div>
          </div>
        </fieldset>
        <fieldset>
          <legend><span class="n">3</span> Votre demande</legend>
          <div class="form-grid">
            <div class="full"><label for="service">Service souhaité <span class="req">*</span></label><select id="service" name="service" data-label="Service" required><option value="">Choisir…</option>{opts([s[1] for s in SERVICES] + ["Autre / je ne sais pas"])}</select><p class="field-error" data-error-for="service"></p></div>
            <div class="full"><label for="besoin">Description du besoin ou du problème <span class="req">*</span></label><textarea id="besoin" name="description" data-label="Description" required placeholder="Décrivez les symptômes, le contexte, depuis quand…"></textarea><p class="field-error" data-error-for="description"></p></div>
            <div class="full"><span class="sr-only" id="urg-l">Niveau d'urgence</span><label aria-hidden="true">Niveau d'urgence</label>
              <div class="radio-group" role="radiogroup" aria-labelledby="urg-l">
                <label><input type="radio" name="urgence" data-label="Urgence" value="Pas urgent" checked> Pas urgent</label>
                <label><input type="radio" name="urgence" value="Dans la semaine"> Dans la semaine</label>
                <label><input type="radio" name="urgence" value="Urgent"> Urgent</label>
              </div></div>
          </div>
        </fieldset>
        <fieldset>
          <legend><span class="n">4</span> Lieu d'intervention</legend>
          <div class="form-grid">
            <div><label for="commune">Commune <span class="req">*</span></label><select id="commune" name="commune" data-label="Commune" required><option value="">Choisir…</option>{opts(sorted(COMMUNES_OK + COMMUNES_REQ))}</select><p class="field-error" data-error-for="commune"></p></div>
            <div><label for="quartier">Quartier <span class="req">*</span></label><input id="quartier" name="quartier" data-label="Quartier" required><p class="field-error" data-error-for="quartier"></p></div>
            <div class="full"><label for="adresse">Adresse ou point de repère <span class="req">*</span></label><input id="adresse" name="adresse" data-label="Adresse" required placeholder="Avenue, numéro, repère connu…"><p class="field-error" data-error-for="adresse"></p></div>
            <div class="full"><label for="acces">Précisions d'accès <span class="opt">(facultatif)</span></label><input id="acces" name="acces" data-label="Accès" placeholder="Portail bleu, 2e étage…"></div>
          </div>
        </fieldset>
        <fieldset>
          <legend><span class="n">5</span> Vos disponibilités</legend>
          <div class="form-grid">
            <div><label for="date">Date souhaitée</label><input id="date" name="date" data-label="Date souhaitée" type="date"></div>
            <div><label for="plage">Plage horaire préférée</label><select id="plage" name="plage" data-label="Plage horaire">{opts(["Matin (8h – 12h)","Après-midi (12h – 15h)","Fin de journée (15h – 18h)","Peu importe"])}</select></div>
          </div>
        </fieldset>
        <fieldset>
          <label class="consent"><input type="checkbox" name="consentement" required data-msg="Votre accord est nécessaire pour traiter la demande."> <span>J'accepte que mes informations soient utilisées par JE SUIS VÉTO uniquement pour traiter ma demande et me recontacter, conformément à la <a href="confidentialite.html" target="_blank">politique de confidentialité</a>.</span></label>
          <p class="field-error" data-error-for="consentement"></p>
        </fieldset>
        <div class="form-actions">
          <button type="submit" class="btn btn--primary">{I("send")} Envoyer ma demande</button>
          <small><span class="req">*</span> champs obligatoires</small>
        </div>
      </form>
      <div class="form-success" id="rdv-ok" role="status">
        <div class="ok">{I("ok")}</div>
        <h2>Merci, votre demande est prête !</h2>
        <p class="muted" data-result-text></p>
        <a data-wa-result class="btn btn--wa">{I("wa")} Envoyer sur WhatsApp</a>
      </div>
    </div>
  </div>
</section>
'''
write("rendez-vous.html", "Prendre rendez-vous — JE SUIS VÉTO", "Demandez une intervention vétérinaire à domicile ou sur votre site d'élevage à Kinshasa. Notre équipe vous rappelle pour confirmer.", rdv)

# ------------------------------------------------------------------ ÉQUIPE
team = page_hero("Notre équipe", "Des professionnels qualifiés et passionnés, au service de vos animaux.", P["women_dog"], "Notre équipe") + f'''
<section class="section">
  <div class="container founder">
    <div class="founder-photo reveal">
      <img src="{U(P['dr'], 900)}" alt="Portrait du Dr Dewey MUKAMBA (à remplacer)">
      <div class="founder-badge"><div><strong>Médecin vétérinaire</strong><small>Fondateur de JE SUIS VÉTO</small></div></div>
    </div>
    <div class="founder-text reveal">
      <p class="founder-label">Le fondateur</p>
      <h2>Dr Dewey MUKAMBA</h2>
      <p class="founder-role">Fondateur et médecin vétérinaire</p>
      <p>À l'origine de JE SUIS VÉTO, le Docteur Dewey MUKAMBA a fait un choix simple : aller vers les animaux plutôt que d'attendre qu'ils viennent au cabinet. Il porte la vision d'un service vétérinaire mobile, accessible et professionnel, d'abord à Kinshasa puis dans d'autres villes de la RDC.</p>
      <blockquote class="founder-quote">« Les soins vétérinaires viennent jusqu'à vous. »<cite>La promesse de JE SUIS VÉTO</cite></blockquote>
      <div class="founder-actions">
        <a href="fondateur.html" class="btn btn--primary">Lire sa biographie</a>
        <a href="rendez-vous.html" class="btn btn--ghost">Prendre rendez-vous</a>
      </div>
    </div>
  </div>
</section>
<section class="section section--soft">
  <div class="container">
    <div class="section-head reveal"><h2>L'équipe</h2><p>Vétérinaires, éducateurs et assistants : ils interviennent chaque jour à vos côtés.</p></div>
    <div class="members-grid">{team_cards(TEAM[1:])}</div>
  </div>
</section>
<section class="section">
  <div class="container two-col">
    <div class="reveal">
      <h2>Rejoindre l'équipe</h2>
      <p>JE SUIS VÉTO grandit et recherche des profils motivés pour accompagner son développement à Kinshasa puis en RDC.</p>
      <a href="contact.html" class="btn btn--primary">Nous écrire</a>
    </div>
    <img class="rounded-img reveal" src="{U(P['surgery'], 900)}" alt="" loading="lazy">
  </div>
</section>
'''
write("equipe.html", "Notre équipe — JE SUIS VÉTO", "Découvrez les vétérinaires et éducateurs de JE SUIS VÉTO, cabinet vétérinaire ambulant à Kinshasa.", team)

bio = page_hero("Dr Dewey MUKAMBA", "Fondateur de JE SUIS VÉTO et médecin vétérinaire à Kinshasa.", P["clinic"], '<a href="equipe.html">Notre équipe</a> / Biographie') + f'''
<section class="section">
  <div class="container bio-layout">
    <aside class="bio-card reveal">
      <img src="{U(P['dr'], 700)}" alt="Portrait du Dr Dewey MUKAMBA (à remplacer)">
      <div class="bio-card-body">
        <h2>Dr Dewey MUKAMBA</h2>
        <p>Fondateur et médecin vétérinaire</p>
        <div class="team-social" style="justify-content:flex-start">
          <a href="#" aria-label="Facebook">{I("fb")}</a><a href="#" aria-label="LinkedIn">{I("in")}</a><a href="#" aria-label="Instagram">{I("ig")}</a>
        </div>
        <a href="rendez-vous.html" class="btn btn--primary">Prendre rendez-vous</a>
      </div>
    </aside>
    <article class="article bio-article reveal">
      <h2>Qui est le Dr Dewey MUKAMBA ?</h2>
      <p>Médecin vétérinaire, le Docteur Dewey MUKAMBA est le fondateur et promoteur de JE SUIS VÉTO, le cabinet vétérinaire ambulant de Kinshasa. {ph("origine, parcours personnel, ce qui l'a mené vers la médecine vétérinaire")}</p>
      <h2>Formation</h2>
      <p>{ph("diplômes, établissements et années d'obtention")}</p>
      <h2>Parcours professionnel</h2>
      <p>{ph("expériences : cliniques, élevages, institutions, projets menés")}</p>
      <h2>Pourquoi JE SUIS VÉTO ?</h2>
      <p>À Kinshasa, de nombreux propriétaires d'animaux et éleveurs renoncent aux soins vétérinaires à cause de la distance, des embouteillages ou de la difficulté à transporter un animal. Face à ce constat, le Dr Dewey MUKAMBA a choisi d'inverser la logique : c'est le vétérinaire qui se déplace, avec le matériel nécessaire pour examiner, soigner, vacciner et conseiller.</p>
      <h2>Domaines d'expertise</h2>
      <p>{ph("spécialités et domaines de compétence")}</p>
      <h2>Sa vision</h2>
      <p>Faire de JE SUIS VÉTO la référence des soins vétérinaires de proximité en République démocratique du Congo, en commençant par Kinshasa puis en étendant le modèle à d'autres villes du pays.</p>
      <div class="bio-cta">
        <a href="equipe.html" class="btn btn--ghost">Retour à l'équipe</a>
        <a href="contact.html" class="btn btn--primary">Le contacter</a>
      </div>
    </article>
  </div>
</section>
'''
write("fondateur.html", "Dr Dewey MUKAMBA, fondateur — JE SUIS VÉTO", "Biographie du Dr Dewey MUKAMBA, médecin vétérinaire et fondateur de JE SUIS VÉTO, cabinet vétérinaire ambulant à Kinshasa.", bio)

# ------------------------------------------------------------------ CONSEILS
cats = [("all", "Tous"), ("chiens", "Chiens"), ("chats", "Chats"), ("elevage", "Élevage"), ("alimentation", "Alimentation"), ("education", "Éducation")]
filters = "".join(f'<button class="filter-btn{" is-active" if k == "all" else ""}" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{l}</button>' for k, l in cats)
blog = page_hero("Conseils et actualités", "Conseils pratiques pour vos animaux et dernières nouvelles de JE SUIS VÉTO.", P["puppy_run"], "Conseils") + f'''
<section class="section">
  <div class="container">
    <div class="search-box"><label for="q" class="sr-only">Rechercher un article</label>{I("search")}<input id="q" type="search" placeholder="Rechercher un conseil…"></div>
    <div class="filters" data-filter-group="#articles" data-search="#q" data-empty="#no-article">{filters}</div>
    <div class="grid grid-3" id="articles">{article_cards(ARTICLES)}</div>
    <p class="empty-msg" id="no-article">Aucun article ne correspond à votre recherche.</p>
    <div class="notice mt-2">{I("info")}<div>Les contenus médicaux publiés sont validés par un vétérinaire de l'équipe. Ils ne remplacent pas une consultation.</div></div>
  </div>
</section>
'''
write("conseils.html", "Conseils et actualités — JE SUIS VÉTO", "Conseils vétérinaires pratiques : vaccination, vermifugation, alimentation, chaleur, éducation du chiot, biosécurité en élevage.", blog)

# ------------------------------------------------------------------ ARTICLE (modèle)
art = f'''<section class="page-hero">
  <img src="{U(P['beagle'], 1600)}" alt="">
  <div class="container">
    <div class="breadcrumb"><a href="index.html">Accueil</a> / <a href="conseils.html">Conseils</a> / Chiens</div>
    <span class="tag" style="background:#fff">Chiens</span>
    <h1 style="margin-top:.6rem">Pourquoi vacciner son chien chaque année ?</h1>
    <p>12 novembre 2026 · Par l'équipe JE SUIS VÉTO · 4 min de lecture</p>
  </div>
</section>
<section class="section">
  <div class="container">
    <article class="article">
      <img class="article-cover" src="{U(P['beagle'], 1400)}" alt="Un beagle">
      <p>La vaccination est l'un des gestes les plus importants pour protéger la santé de votre chien. Elle lui permet de développer des défenses contre des maladies graves, parfois mortelles, et limite leur propagation aux autres animaux.</p>
      <h2>Contre quelles maladies ?</h2>
      <p>Le programme de vaccination est défini par le vétérinaire selon l'âge, le mode de vie et l'environnement de l'animal. Il cible notamment :</p>
      <ul>
        <li>la rage, maladie mortelle et transmissible à l'homme ;</li>
        <li>la maladie de Carré ;</li>
        <li>la parvovirose, particulièrement dangereuse pour les chiots ;</li>
        <li>l'hépatite de Rubarth et la leptospirose.</li>
      </ul>
      <h2>À quel âge commencer ?</h2>
      <p>La primovaccination débute généralement chez le chiot de quelques semaines, avec plusieurs injections espacées. Des rappels réguliers sont ensuite nécessaires pour maintenir la protection tout au long de la vie.</p>
      <h2>Le vétérinaire vient chez vous</h2>
      <p>Avec JE SUIS VÉTO, la vaccination se fait à domicile : moins de stress pour votre chien, et un carnet de santé tenu à jour par notre équipe.</p>
      <div class="author-box"><img src="{U(P['dr'], 200)}" alt=""><div><strong>Équipe JE SUIS VÉTO</strong><p>Article rédigé et validé par nos vétérinaires.</p></div></div>
      <div class="share"><strong>Partager :</strong>
        <a data-share="facebook" aria-label="Partager sur Facebook">{I("fb")}</a>
        <a data-share="whatsapp" aria-label="Partager sur WhatsApp">{I("wa")}</a>
        <a data-share="x" aria-label="Partager sur X">{I("xsoc")}</a>
        <a data-share="linkedin" aria-label="Partager sur LinkedIn">{I("in")}</a>
      </div>
    </article>
  </div>
</section>
<section class="section section--soft">
  <div class="container">
    <div class="section-head"><h2>Articles similaires</h2></div>
    <div class="grid grid-3">{article_cards(ARTICLES[2:4] + ARTICLES[5:6])}</div>
  </div>
</section>
'''
write("article.html", "Pourquoi vacciner son chien chaque année ? — JE SUIS VÉTO", "Rage, Carré, parvovirose : pourquoi et quand vacciner son chien. Conseils de l'équipe JE SUIS VÉTO.", art)

# ------------------------------------------------------------------ ACTIVITÉS
GAL = [
  (P["hero1"], "domicile", "Consultation à domicile — Gombe", False),
  (P["hero3"], "elevage", "Visite d'un élevage bovin", False),
  (P["chicken"], "elevage", "Suivi sanitaire d'une basse-cour", True),
  (P["hero2"], "domicile", "Soins d'un chat à domicile", False),
  (P["corgi"], "dressage", "Séance d'éducation canine", True),
  (P["surgery"], "campagne", "Journée de soins", False),
  (P["two_dogs"], "dressage", "Socialisation entre chiens", False),
  (P["kittens"], "campagne", "Campagne de vaccination", False),
  (P["beagle"], "domicile", "Contrôle annuel", False),
]
gfil = [("all", "Tout"), ("domicile", "À domicile"), ("elevage", "Élevage"), ("dressage", "Dressage"), ("campagne", "Campagnes")]
gal_html = "".join(f'''<figure class="gallery-item reveal" data-cat="{c}" tabindex="0" role="button" aria-label="Agrandir : {t}" style="margin:0">
  <img src="{U(img, 700)}" alt="{t}" loading="lazy">{f'<span class="play-btn">{I("play")}</span>' if vid else ''}
  <figcaption>{t}</figcaption>
</figure>''' for img, c, t, vid in GAL)
act = page_hero("Nos activités", "Nos interventions et campagnes sur le terrain, en images.", P["hero3"], "Nos activités") + f'''
<section class="section">
  <div class="container">
    <div class="filters" data-filter-group="#gallery">{"".join(f'<button class="filter-btn{" is-active" if k == "all" else ""}" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{l}</button>' for k, l in gfil)}</div>
    <div class="gallery" id="gallery">{gal_html}</div>
    <div class="notice mt-2">{I("info")}<div>Toute photo montrant des personnes ou des propriétés identifiables est publiée avec leur autorisation.</div></div>
  </div>
</section>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="Photo agrandie">
  <button class="lightbox-close" aria-label="Fermer">{I("x")}</button>
  <div><img src="" alt=""><p></p></div>
</div>
'''
write("activites.html", "Nos activités — JE SUIS VÉTO", "Photos et vidéos des interventions de JE SUIS VÉTO : soins à domicile, visites d'élevage, dressage et campagnes.", act)

# ------------------------------------------------------------------ ZONES
zones = page_hero("Zones d'intervention", "Les communes de Kinshasa où nos équipes se déplacent.", P["women_dog"], "Zones d'intervention") + f'''
<section class="section">
  <div class="container">
    <div class="section-head reveal"><h2>Communes desservies</h2><p>Cherchez votre commune ou parcourez la liste par district.</p></div>
    <div class="reveal">{zone_finder("zf-page")}</div>
    <h2 class="text-center" style="margin:4rem 0 1.4rem;font-size:1.6rem">Carte de Kinshasa</h2>
    {embed("https://www.openstreetmap.org/export/embed.html?bbox=15.15%2C-4.50%2C15.45%2C-4.28&amp;layer=mapnik", "Carte de Kinshasa", 420, "reveal")}
  </div>
</section>
<section class="section section--soft">
  <div class="container text-center">
    <h2>Votre commune n'apparaît pas ?</h2>
    <p class="muted" style="max-width:560px;margin:0 auto 1.4rem">Contactez-nous quand même : selon nos tournées, nous pouvons organiser une intervention.</p>
    <a data-wa class="btn btn--wa" data-wa="Bonjour JE SUIS VÉTO, intervenez-vous dans ma commune ?">{I("wa")} Nous demander sur WhatsApp</a>
  </div>
</section>
'''
write("zones.html", "Zones d'intervention — JE SUIS VÉTO", "Communes de Kinshasa desservies par JE SUIS VÉTO pour les soins vétérinaires à domicile et sur site d'élevage.", zones)

# ------------------------------------------------------------------ PARTENARIATS
part = page_hero("Partenariats", "Travaillons ensemble pour la santé animale en RDC.", P["hero3"], "Partenariats") + f'''
<section class="section">
  <div class="container">
    <div class="section-head reveal"><h2>Types de partenariats</h2></div>
    <div class="features features--3">
      <div class="feature reveal"><div class="feature-icon">{I("barn")}</div><h3>Éleveurs et fermes</h3><p>Contrats de suivi sanitaire, visites régulières et plans de prévention pour vos élevages.</p></div>
      <div class="feature reveal"><div class="feature-icon">{I("users")}</div><h3>Associations et ONG</h3><p>Campagnes de vaccination, de sensibilisation et actions en faveur du bien-être animal.</p></div>
      <div class="feature reveal"><div class="feature-icon">{I("globe")}</div><h3>Institutions et entreprises</h3><p>Animaleries, fournisseurs, institutions publiques : construisons des projets communs.</p></div>
    </div>
    <h3 class="text-center mt-2" style="margin-bottom:1.2rem">Ils nous font confiance</h3>
    <div class="partner-logos">{"".join(f'<div class="partner-logo">Logo partenaire {i}</div>' for i in range(1, 6))}</div>
  </div>
</section>
<section class="section section--soft">
  <div class="container" style="max-width:880px">
    <div class="section-head"><h2>Proposer un partenariat</h2></div>
    <div class="form-card">
      <form data-form="partenariat" data-success="#part-ok" novalidate>
        <div class="form-grid">
          <div><label for="p-org">Organisation <span class="req">*</span></label><input id="p-org" name="organisation" data-label="Organisation" required><p class="field-error" data-error-for="organisation"></p></div>
          <div><label for="p-type">Type de structure <span class="req">*</span></label><select id="p-type" name="type" data-label="Type" required><option value="">Choisir…</option>{opts(["Élevage / ferme","Association / ONG","Institution publique","Entreprise","Autre"])}</select><p class="field-error" data-error-for="type"></p></div>
          <div><label for="p-nom">Nom du contact <span class="req">*</span></label><input id="p-nom" name="contact" data-label="Contact" autocomplete="name" required><p class="field-error" data-error-for="contact"></p></div>
          <div><label for="p-tel">Téléphone <span class="req">*</span></label><input id="p-tel" name="telephone" data-label="Téléphone" type="tel" required data-msg="Indiquez un numéro valide."><p class="field-error" data-error-for="telephone"></p></div>
          <div class="full"><label for="p-mail">E-mail <span class="opt">(facultatif)</span></label><input id="p-mail" name="email" data-label="E-mail" type="email"></div>
          <div class="full"><label for="p-msg">Votre proposition <span class="req">*</span></label><textarea id="p-msg" name="message" data-label="Proposition" required></textarea><p class="field-error" data-error-for="message"></p></div>
          <div class="full"><label class="consent"><input type="checkbox" name="consentement" required data-msg="Votre accord est nécessaire."> <span>J'accepte que ces informations soient utilisées pour traiter ma proposition, conformément à la <a href="confidentialite.html" target="_blank">politique de confidentialité</a>.</span></label><p class="field-error" data-error-for="consentement"></p></div>
        </div>
        <div class="form-actions mt-2"><button type="submit" class="btn btn--primary">{I("send")} Envoyer ma proposition</button></div>
      </form>
      <div class="form-success" id="part-ok" role="status">
        <div class="ok">{I("ok")}</div>
        <h2>Merci pour votre proposition !</h2>
        <p class="muted" data-result-text></p>
        <a data-wa-result class="btn btn--wa">{I("wa")} Envoyer sur WhatsApp</a>
      </div>
    </div>
  </div>
</section>
'''
write("partenariats.html", "Partenariats — JE SUIS VÉTO", "Éleveurs, associations, institutions : proposez un partenariat à JE SUIS VÉTO pour la santé animale en RDC.", part)

# ------------------------------------------------------------------ CONTACT
contact = page_hero("Contact", "Une question, une demande ? Nous sommes joignables par téléphone, WhatsApp ou e-mail.", P["hero2"], "Contact") + f'''
<section class="section">
  <div class="container">
    <div class="features features--contact">
      <div class="feature reveal"><div class="feature-icon">{I("phone")}</div><h3>Téléphone</h3><p><a href="tel:{PHONE_TEL}">{PHONE}</a></p></div>
      <div class="feature reveal"><div class="feature-icon">{I("wa")}</div><h3>WhatsApp</h3><p><a data-wa>Écrire un message</a></p></div>
      <div class="feature reveal"><div class="feature-icon">{I("mail")}</div><h3>E-mail</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
      <div class="feature reveal"><div class="feature-icon">{I("pin")}</div><h3>Zone</h3><p>Kinshasa, RDC<br><a href="zones.html">Voir les communes</a></p></div>
    </div>
  </div>
</section>
<section class="section section--soft">
  <div class="container two-col" style="align-items:start">
    <div class="form-card reveal">
      <h2 style="font-size:1.5rem">Écrivez-nous</h2>
      <p class="muted">Pour une demande d'intervention, utilisez plutôt le <a href="rendez-vous.html">formulaire de rendez-vous</a>.</p>
      <form data-form="contact" data-success="#contact-ok" novalidate>
        <div class="form-grid">
          <div><label for="c-nom">Nom <span class="req">*</span></label><input id="c-nom" name="nom" data-label="Nom" autocomplete="name" required><p class="field-error" data-error-for="nom"></p></div>
          <div><label for="c-tel">Téléphone <span class="req">*</span></label><input id="c-tel" name="telephone" data-label="Téléphone" type="tel" required data-msg="Indiquez un numéro valide."><p class="field-error" data-error-for="telephone"></p></div>
          <div class="full"><label for="c-msg">Message <span class="req">*</span></label><textarea id="c-msg" name="message" data-label="Message" required></textarea><p class="field-error" data-error-for="message"></p></div>
          <div class="full"><label class="consent"><input type="checkbox" name="consentement" required data-msg="Votre accord est nécessaire."> <span>J'accepte que ces informations soient utilisées pour me répondre, conformément à la <a href="confidentialite.html" target="_blank">politique de confidentialité</a>.</span></label><p class="field-error" data-error-for="consentement"></p></div>
        </div>
        <div class="form-actions mt-2"><button type="submit" class="btn btn--primary">{I("send")} Envoyer</button></div>
      </form>
      <div class="form-success" id="contact-ok" role="status">
        <div class="ok">{I("ok")}</div>
        <h2>Merci pour votre message !</h2>
        <p class="muted" data-result-text></p>
        <a data-wa-result class="btn btn--wa">{I("wa")} Envoyer sur WhatsApp</a>
      </div>
    </div>
    <div class="reveal">
      <div class="card" style="padding:1.8rem;margin-bottom:1.6rem">
        <h3>{I("clock", "").replace('<svg', '<svg style="width:22px;height:22px;vertical-align:-4px;color:var(--green-600)"')} Horaires</h3>
        <ul class="hours">
          <li><span>Lundi – Vendredi</span><strong>8h – 18h</strong></li>
          <li><span>Samedi</span><strong>8h – 14h</strong></li>
          <li><span>Dimanche</span><strong>Urgences sur appel</strong></li>
        </ul>
      </div>
      {embed("https://www.openstreetmap.org/export/embed.html?bbox=15.25%2C-4.35%2C15.35%2C-4.29&amp;layer=mapnik", "Carte de Kinshasa", 300)}
      <div class="socials" style="margin-top:1.4rem">
        <a href="#" aria-label="Facebook" style="background:var(--green-700)">{I("fb")}</a>
        <a href="#" aria-label="Instagram" style="background:var(--green-700)">{I("ig")}</a>
        <a href="#" aria-label="TikTok" style="background:var(--green-700)">{I("tt")}</a>
        <a href="#" aria-label="YouTube" style="background:var(--green-700)">{I("yt")}</a>
      </div>
    </div>
  </div>
</section>
'''
write("contact.html", "Contact — JE SUIS VÉTO", "Contactez JE SUIS VÉTO par téléphone, WhatsApp ou e-mail. Cabinet vétérinaire ambulant à Kinshasa.", contact)

# pages légales, FAQ, plan du site, 404, sitemap, robots
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages_legales
pages_produits.build(PROD_CTX)
pages_legales.build(dict(I=I, P=P, write=write, page_hero=page_hero, OUT=OUT, PHONE=PHONE, PHONE_TEL=PHONE_TEL, EMAIL=EMAIL))

# favicon
with open(os.path.join(OUT, "assets/img/favicon.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#1b7a4f"/>'
            '<g transform="translate(4 4)" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            + I("paw").split('aria-hidden="true">')[1].replace("</svg>", "") + '</g></svg>')
print("ok")
