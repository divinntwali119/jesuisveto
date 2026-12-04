# -*- coding: utf-8 -*-
"""Catalogue de produits : section d'accueil et page « Nos produits ».
Les commandes se font sur WhatsApp Business (numéro dans assets/js/main.js).
Importé par generer-pages.py."""


def img(pid, w=700):
    return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=75"


# Catégories : (clé, nom, description, photo)
CATEGORIES = [
    ("chiens-chats", "Aliments chiens & chats", "Croquettes, friandises", "1589924691995-400dc9ecc119"),
    ("hygiene", "Hygiène & soins", "Shampoings, lotions", "1629198688000-71f23e745b6e"),
    ("veterinaire", "Produits vétérinaires", "Vermifuges, antiparasitaires", "1584308666744-24d5c474f2ae"),
    ("betail", "Aliments pour bétail", "Volailles, porcs, bovins", "1548550023-2bdb3c5beed7"),
    ("accessoires", "Accessoires & autres", "Jouets, colliers", "1591946614720-90a587da4a36"),
]
CAT_LABEL = {k: n for k, n, _, _ in CATEGORIES}

# Produits d'exemple : (catégorie, nom, format, description, photo, sur avis vétérinaire)
# À remplacer par le vrai catalogue (noms, marques, formats, photos, prix).
PRODUITS = [
    ("chiens-chats", "Croquettes chien adulte", "Sac de 15 kg", "Aliment complet pour chiens adultes de toutes tailles.", "1589924691995-400dc9ecc119", False),
    ("chiens-chats", "Croquettes chiot", "Sac de 3 kg", "Pour la croissance des chiots jusqu'à 12 mois.", "1525253086316-d0c936c814f8", False),
    ("chiens-chats", "Croquettes chat", "Sac de 2 kg", "Aliment complet pour chats adultes, stérilisés ou non.", "1574158622682-e40e69881006", False),
    ("chiens-chats", "Friandises pour chien", "Sachet de 500 g", "Récompenses idéales pour l'éducation et le dressage.", "1568640347023-a616a30bc3bd", False),
    ("hygiene", "Shampoing anti-puces chien", "Flacon de 250 ml", "Lave le pelage et aide à éliminer puces et tiques.", "1516734212186-a967f81ad0d7", False),
    ("hygiene", "Shampoing doux chat et chiot", "Flacon de 250 ml", "Formule douce pour les peaux sensibles.", "1629198688000-71f23e745b6e", False),
    ("hygiene", "Lotion nettoyante oreilles", "Flacon de 100 ml", "Pour l'hygiène régulière des oreilles des chiens et chats.", "1620916566398-39f1143ab7be", False),
    ("veterinaire", "Vermifuge chien et chat", "Boîte de comprimés", "Traitement contre les vers intestinaux.", "1584308666744-24d5c474f2ae", True),
    ("veterinaire", "Antiparasitaire en pipettes", "Boîte de 3 pipettes", "Protection contre les puces et les tiques.", "1631549916768-4119b2e5f926", True),
    ("veterinaire", "Vitamines et minéraux volailles", "Sachet de 100 g", "Complément à diluer dans l'eau de boisson.", "1471864190281-a93a3070b6de", False),
    ("betail", "Aliment volaille démarrage", "Sac de 25 kg", "Pour poussins et poulets de chair, de 0 à 3 semaines.", "1548550023-2bdb3c5beed7", False),
    ("betail", "Aliment porc croissance", "Sac de 50 kg", "Aliment complet pour porcs en croissance.", "1516467508483-a7212febe31a", False),
    ("betail", "Pierre à lécher", "Bloc de 5 kg", "Complément minéral pour bovins, chèvres et moutons.", "1500595046743-cd271d694d30", False),
    ("accessoires", "Jouet à mâcher pour chien", "À l'unité", "Résistant, pour occuper et calmer votre chien.", "1591946614720-90a587da4a36", False),
    ("accessoires", "Collier réglable", "Tailles S à L", "Collier confortable et solide pour chien.", "1608096299210-db7e38487075", False),
]


def product_card(ctx, cat, name, fmt, desc, pid, vet):
    I = ctx["I"]
    msg = f"Bonjour JE SUIS VÉTO, je souhaite commander : {name} ({fmt}). Quantité : "
    vet_chip = '<span class="svc-chip svc-chip--vet">Sur avis vétérinaire</span>' if vet else ""
    return f'''<article class="svc-card prod-card reveal" data-cat="{cat}">
  <div class="svc-media">
    <img src="{img(pid)}" alt="{name}" loading="lazy">
    <div class="svc-chips"><span class="svc-chip">{CAT_LABEL[cat]}</span>{vet_chip}</div>
  </div>
  <div class="svc-body">
    <div class="svc-head">
      <h3>{name}</h3>
      <span class="svc-badge">{fmt}</span>
    </div>
    <p class="svc-desc">{desc}</p>
    <div class="svc-foot">
      <span class="svc-price">Prix sur demande</span>
      <a data-wa="{msg}" class="svc-book svc-book--wa">Commander <span class="svc-book-arrow">{I("wa")}</span></a>
    </div>
  </div>
</article>'''


def home_section(ctx):
    """Section « Nos produits » de l'accueil : une tuile par catégorie."""
    I = ctx["I"]
    tiles = "".join(f'''<a href="produits.html?cat={k}" class="cat-tile reveal">
  <img src="{img(pid, 600)}" alt="" loading="lazy">
  <span class="cat-tile-text"><strong>{n}</strong><small>{d}</small></span>
  <span class="cat-tile-arrow">{I("arrow")}</span>
</a>''' for k, n, d, pid in CATEGORIES)
    return f'''
<section class="section">
  <div class="container">
    <div class="section-head reveal">
      <h2>Nos produits</h2>
      <p>Aliments, produits d'hygiène et produits vétérinaires pour vos animaux de compagnie et votre bétail. Commandez directement sur WhatsApp.</p>
    </div>
    <div class="cat-grid">{tiles}</div>
    <div class="text-center mt-2"><a href="produits.html" class="btn btn--primary">Voir tous les produits</a></div>
  </div>
</section>
'''


def build(ctx):
    I, write, page_hero, P = ctx["I"], ctx["write"], ctx["page_hero"], ctx["P"]
    filters = '<button class="filter-btn is-active" data-filter="all" aria-pressed="true">Tous</button>' + "".join(
        f'<button class="filter-btn" data-filter="{k}" aria-pressed="false">{n}</button>' for k, n, _, _ in CATEGORIES)
    cards = "".join(product_card(ctx, *p) for p in PRODUITS)
    body = page_hero("Nos produits", "Aliments, hygiène, produits vétérinaires et aliments pour bétail. Choisissez vos produits et commandez sur WhatsApp.", P["food"], "Nos produits") + f'''
<section class="section">
  <div class="container">
    <div class="search-box"><label for="q-prod" class="sr-only">Rechercher un produit</label>{I("search")}<input id="q-prod" type="search" placeholder="Rechercher un produit…"></div>
    <div class="filters" data-filter-group="#produits" data-search="#q-prod" data-empty="#no-prod">{filters}</div>
    <div class="svc-grid svc-grid--stack" id="produits">{cards}</div>
    <p class="empty-msg" id="no-prod">Aucun produit ne correspond à votre recherche. Écrivez-nous sur <a data-wa="Bonjour JE SUIS VÉTO, je cherche un produit :">WhatsApp</a> : nous pouvons peut-être vous le procurer.</p>
  </div>
</section>

<section class="section section--soft">
  <div class="container">
    <div class="section-head reveal">
      <h2>Comment commander</h2>
      <p>Pas de paiement en ligne : tout se règle directement avec notre équipe sur WhatsApp.</p>
    </div>
    <div class="steps steps--3">
      <div class="step reveal"><div class="step-num">1</div><h3>Choisissez vos produits</h3><p>Parcourez le catalogue et cliquez sur « Commander ».</p></div>
      <div class="step reveal"><div class="step-num">2</div><h3>Échangez sur WhatsApp</h3><p>Le message est déjà rédigé : indiquez la quantité et envoyez-le.</p></div>
      <div class="step reveal"><div class="step-num">3</div><h3>Nous confirmons</h3><p>Prix, disponibilité, paiement et livraison ou retrait sont confirmés avec vous.</p></div>
    </div>
    <div class="text-center mt-2"><a data-wa="Bonjour JE SUIS VÉTO, je souhaite commander plusieurs produits :" class="btn btn--wa">Commander plusieurs produits</a></div>
  </div>
</section>
'''
    write("produits.html", "Nos produits — JE SUIS VÉTO",
          "Croquettes pour chiens et chats, shampoings, produits vétérinaires et aliments pour bétail à Kinshasa. Commande simple sur WhatsApp.", body)
