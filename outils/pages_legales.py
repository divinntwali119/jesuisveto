# -*- coding: utf-8 -*-
"""Pages légales, FAQ, plan du site, 404, sitemap et robots.txt.
Importé par generer-pages.py, qui fournit les fonctions communes via `ctx`."""
import os

MAJ = "4 décembre 2026"
DOMAIN = "https://www.votre-domaine.cd"   # À remplacer par le vrai domaine


def ph(t):
    """Marqueur visible d'une information à compléter par le client."""
    return f'<span class="ph">[À compléter : {t}]</span>'


def build(ctx):
    I, P, write, page_hero, OUT = ctx["I"], ctx["P"], ctx["write"], ctx["page_hero"], ctx["OUT"]
    PHONE, PHONE_TEL, EMAIL = ctx["PHONE"], ctx["PHONE_TEL"], ctx["EMAIL"]
    tel = f'<a href="tel:{PHONE_TEL}">{PHONE}</a>'
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

    def simple_head(title, lead, crumb):
        """En-tête sobre (sans grande image) pour les pages pratiques et juridiques."""
        return f'''<header class="doc-head">
  <div class="container">
    <nav class="post-crumb" aria-label="Fil d'Ariane"><a href="index.html">Accueil</a><span>/</span>{crumb}</nav>
    <h1>{title}</h1>
    <p class="doc-lead">{lead}</p>
  </div>
</header>
'''

    def legal(name, title, lead, desc, sections, extra=""):
        toc = "".join(f'<li><a href="#{sid}">{h}</a></li>' for sid, h, _ in sections)
        body = "".join(f'<section id="{sid}"><h2>{h}</h2>{html}</section>' for sid, h, html in sections)
        page = simple_head(title, lead, title) + f'''
<section class="section doc-body">
  <div class="container legal-layout">
    <aside class="legal-toc" aria-label="Sommaire"><strong>Sommaire</strong><ol>{toc}</ol></aside>
    <article class="article legal">
      <p class="updated">Dernière mise à jour : {MAJ}</p>
      {body}{extra}
    </article>
  </div>
</section>
'''
        write(name, f"{title} — JE SUIS VÉTO", desc, page)

    # ------------------------------------------------------------ Mentions légales
    legal("mentions-legales.html", "Mentions légales",
          "Les informations sur l'éditeur et l'hébergeur du site.",
          "Mentions légales du site JE SUIS VÉTO : éditeur, directeur de la publication, hébergeur, propriété intellectuelle.", [
        ("editeur", "Éditeur du site", f'''<p>Le présent site est édité par :</p>
<ul>
  <li><strong>Dénomination :</strong> JE SUIS VÉTO</li>
  <li><strong>Forme juridique :</strong> {ph("forme juridique (ex. SARL, Ets)")}</li>
  <li><strong>Siège social :</strong> {ph("adresse complète")}, Kinshasa, République démocratique du Congo</li>
  <li><strong>RCCM :</strong> {ph("numéro RCCM")}</li>
  <li><strong>Identification nationale :</strong> {ph("numéro Id. Nat.")}</li>
  <li><strong>Numéro d'impôt :</strong> {ph("numéro d'impôt")}</li>
  <li><strong>Téléphone :</strong> {tel}</li>
  <li><strong>E-mail :</strong> {mail}</li>
</ul>'''),
        ("publication", "Directeur de la publication", "<p>Docteur Dewey MUKAMBA, promoteur de JE SUIS VÉTO.</p>"),
        ("profession", "Exercice de la profession vétérinaire", f'''<p>Les actes vétérinaires proposés par JE SUIS VÉTO sont réalisés par des médecins vétérinaires habilités à exercer en République démocratique du Congo.</p>
<ul>
  <li><strong>Ordre professionnel :</strong> {ph("nom exact de l'Ordre des médecins vétérinaires de la RDC")}</li>
  <li><strong>Numéro d'inscription du Dr Dewey MUKAMBA :</strong> {ph("numéro d'inscription")}</li>
</ul>'''),
        ("hebergement", "Hébergement", f'''<p>Le site est hébergé par :</p>
<ul>
  <li><strong>Hébergeur :</strong> {ph("nom de l'hébergeur retenu, ex. Netlify ou GitHub Pages")}</li>
  <li><strong>Adresse :</strong> {ph("adresse de l'hébergeur")}</li>
  <li><strong>Contact :</strong> {ph("site web ou téléphone de l'hébergeur")}</li>
</ul>'''),
        ("realisation", "Conception et réalisation", f"<p>Site conçu et réalisé par {ph('nom du prestataire ou du développeur')}.</p>"),
        ("propriete", "Propriété intellectuelle", '''<p>L'ensemble des éléments du site (textes, logo, photographies, vidéos, mise en page, code) est la propriété de JE SUIS VÉTO ou de ses partenaires, sauf mention contraire. Toute reproduction, représentation ou adaptation, totale ou partielle, sans autorisation écrite préalable est interdite.</p>
<p>Les marques et logos de tiers éventuellement présents sur le site restent la propriété de leurs titulaires.</p>'''),
        ("credits", "Crédits photographiques", f'''<p>Photographies : JE SUIS VÉTO, sauf mention contraire. {ph("liste des auteurs des photos")}</p>
<p>Certaines images d'illustration provisoires proviennent de la banque d'images libre de droits Unsplash. Elles seront remplacées par des photographies propres à JE SUIS VÉTO.</p>
<p>Les photos montrant des personnes ou des propriétés identifiables sont publiées avec l'accord des personnes concernées.</p>'''),
        ("autres", "Conditions d'utilisation et données personnelles", '''<p>L'utilisation du site est régie par les <a href="cgu.html">conditions générales d'utilisation</a>. Le traitement des données personnelles est décrit dans la <a href="confidentialite.html">politique de confidentialité</a> et la <a href="cookies.html">politique de cookies</a>.</p>'''),
    ])

    # ------------------------------------------------------------ Confidentialité
    legal("confidentialite.html", "Politique de confidentialité",
          "Comment nous collectons, utilisons et protégeons vos données personnelles.",
          "Politique de confidentialité de JE SUIS VÉTO : données collectées, finalités, durées de conservation et droits des utilisateurs.", [
        ("responsable", "Responsable du traitement", f'''<p>Le responsable du traitement des données collectées sur ce site est JE SUIS VÉTO, dont les coordonnées figurent dans les <a href="mentions-legales.html">mentions légales</a>.</p>
<p>Pour toute question relative à vos données : {mail}.</p>
<p>Nous traitons vos données dans le respect de la réglementation applicable en République démocratique du Congo en matière de protection des données personnelles, notamment le Code du numérique. {ph("références légales à confirmer par un juriste")}</p>'''),
        ("donnees", "Données collectées", '''<p>Nous collectons uniquement les données nécessaires au traitement de votre demande.</p>
<table>
  <thead><tr><th>Formulaire</th><th>Données</th></tr></thead>
  <tbody>
    <tr><td>Demande de rendez-vous</td><td>Nom, téléphone/WhatsApp, e-mail (facultatif), informations sur l'animal (type, nom, âge, nombre), service souhaité, description du besoin, niveau d'urgence, commune, quartier, adresse ou repère, disponibilités.</td></tr>
    <tr><td>Partenariat</td><td>Organisation, type de structure, nom du contact, téléphone, e-mail (facultatif), proposition.</td></tr>
    <tr><td>Contact</td><td>Nom, téléphone, message.</td></tr>
  </tbody>
</table>
<p>Le site ne propose pas de compte utilisateur, n'utilise pas d'outil de mesure d'audience et n'affiche pas de publicité. L'hébergeur peut enregistrer des données techniques de connexion (adresse IP, date et heure, page consultée) pour assurer la sécurité et le bon fonctionnement du site.</p>'''),
        ("finalites", "Finalités et bases du traitement", '''<ul>
  <li><strong>Traiter votre demande d'intervention</strong> et vous recontacter pour confirmer, reprogrammer ou annuler : sur la base de votre consentement et des mesures préalables à la prestation que vous demandez.</li>
  <li><strong>Traiter vos commandes de produits</strong> passées sur WhatsApp ou par téléphone (confirmation, paiement, livraison) : sur la base du contrat de vente.</li>
  <li><strong>Répondre à vos messages</strong> et étudier les propositions de partenariat : sur la base de votre consentement.</li>
  <li><strong>Assurer le suivi</strong> de l'intervention réalisée (conseils, rappels convenus avec vous).</li>
  <li><strong>Respecter nos obligations légales</strong>, notamment comptables et professionnelles.</li>
</ul>
<p>Vos données ne sont jamais vendues ni utilisées à des fins publicitaires.</p>'''),
        ("destinataires", "Destinataires", f'''<p>Vos données sont accessibles uniquement aux membres habilités de l'équipe JE SUIS VÉTO. Elles peuvent être transmises à nos prestataires techniques, dans la limite de ce qui est nécessaire :</p>
<ul>
  <li>le service de réception des formulaires : {ph("nom du service retenu")} ;</li>
  <li>l'hébergeur du site ;</li>
  <li>WhatsApp (Meta), si vous choisissez de nous transmettre une demande ou une commande par ce canal. Dans ce cas, la politique de confidentialité de WhatsApp s'applique également.</li>
</ul>'''),
        ("transferts", "Transferts hors de la RDC", "<p>Certains prestataires techniques (hébergement, réception des formulaires, messagerie) peuvent stocker les données en dehors de la République démocratique du Congo, notamment aux États-Unis ou dans l'Union européenne. Nous choisissons des prestataires qui offrent des garanties de sécurité et de confidentialité adaptées.</p>"),
        ("conservation", "Durée de conservation", f'''<table>
  <thead><tr><th>Données</th><th>Durée</th></tr></thead>
  <tbody>
    <tr><td>Demandes de rendez-vous non suivies d'une intervention</td><td>{ph("ex. 12 mois après le dernier échange")}</td></tr>
    <tr><td>Données des clients ayant bénéficié d'une intervention</td><td>{ph("ex. 3 ans après la dernière intervention")}</td></tr>
    <tr><td>Propositions de partenariat et messages</td><td>{ph("ex. 3 ans après le dernier échange")}</td></tr>
    <tr><td>Pièces comptables</td><td>Durée prévue par la loi</td></tr>
  </tbody>
</table>'''),
        ("securite", "Sécurité", "<p>Le site est servi en HTTPS. Nous limitons l'accès aux données aux seules personnes qui en ont besoin, et nous ne conservons pas les demandes dans le site lui-même. Aucun dossier médical n'est stocké en ligne.</p>"),
        ("droits", "Vos droits", f'''<p>Vous disposez des droits suivants sur vos données :</p>
<ul>
  <li>droit d'accès et d'obtenir une copie de vos données ;</li>
  <li>droit de rectification des données inexactes ;</li>
  <li>droit à l'effacement ;</li>
  <li>droit d'opposition et de limitation du traitement ;</li>
  <li>droit de retirer votre consentement à tout moment.</li>
</ul>
<p>Pour exercer ces droits, écrivez-nous à {mail} en précisant votre demande. Nous vous répondrons dans un délai de {ph("ex. 30 jours")}. Si vous estimez que vos droits ne sont pas respectés, vous pouvez adresser une réclamation à l'autorité de protection des données compétente en RDC.</p>'''),
        ("mineurs", "Mineurs", "<p>Les formulaires sont destinés aux personnes majeures responsables d'un animal. Si vous avez moins de 18 ans, demandez à un parent ou tuteur de faire la demande.</p>"),
        ("cookies", "Cookies", '<p>Pour savoir quels cookies et contenus tiers sont utilisés et comment gérer vos choix, consultez notre <a href="cookies.html">politique de cookies</a>.</p>'),
        ("modifications", "Modifications", "<p>Nous pouvons mettre à jour cette politique. La date de dernière mise à jour figure en haut de cette page.</p>"),
    ])

    # ------------------------------------------------------------ Cookies
    legal("cookies.html", "Politique de cookies",
          "Les cookies et contenus tiers utilisés sur ce site, et comment gérer vos choix.",
          "Politique de cookies de JE SUIS VÉTO : aucun cookie publicitaire, aucune mesure d'audience. Gérez vos choix pour les contenus tiers.", [
        ("definition", "Qu'est-ce qu'un cookie ?", "<p>Un cookie (ou traceur) est un petit fichier ou une information enregistrée par votre navigateur lorsque vous consultez un site. Il permet par exemple de mémoriser vos préférences.</p>"),
        ("approche", "Notre approche", '''<ul class="check-list">
  <li>''' + I("check") + ''' Aucun cookie publicitaire.</li>
  <li>''' + I("check") + ''' Aucun outil de mesure d'audience.</li>
  <li>''' + I("check") + ''' Aucun traceur de réseau social : les boutons de partage et WhatsApp sont de simples liens, inactifs tant que vous ne cliquez pas.</li>
  <li>''' + I("check") + ''' Les contenus tiers (carte interactive) ne se chargent qu'avec votre accord.</li>
</ul>'''),
        ("liste", "Liste des traceurs et contenus tiers", '''<div class="table-wrap"><table>
  <thead><tr><th>Élément</th><th>Fournisseur</th><th>Finalité</th><th>Durée</th><th>Accord requis</th></tr></thead>
  <tbody>
    <tr><td>Choix de consentement (stockage local <code>jsv-consent</code>)</td><td>JE SUIS VÉTO</td><td>Mémoriser vos choix sur les cookies</td><td>6 mois</td><td>Non (nécessaire)</td></tr>
    <tr><td>Carte interactive</td><td>OpenStreetMap</td><td>Afficher la carte des zones d'intervention. Le fournisseur reçoit votre adresse IP et peut déposer des cookies techniques.</td><td>Selon le fournisseur</td><td>Oui</td></tr>
    <tr><td>Polices de caractères</td><td>Google Fonts</td><td>Afficher la police du site. Votre adresse IP est transmise à Google ; aucun cookie n'est déposé.</td><td>—</td><td>Non (affichage)</td></tr>
    <tr><td>Images d'illustration provisoires</td><td>Unsplash</td><td>Afficher des photos. Votre adresse IP est transmise au fournisseur.</td><td>—</td><td>Non (affichage)</td></tr>
  </tbody>
</table></div>'''),
        ("gerer", "Gérer vos choix", '''<p>Vous pouvez modifier vos choix à tout moment, depuis le lien « Gérer les cookies » en bas de chaque page ou avec le bouton ci-dessous. Votre accord est redemandé tous les 6 mois.</p>
<p><button type="button" class="btn btn--primary" data-cookie-open>Modifier mes choix</button></p>
<p>Vous pouvez aussi configurer votre navigateur pour bloquer ou supprimer les cookies. Le site reste utilisable sans cookie, mais la carte interactive ne s'affichera pas.</p>'''),
        ("plus", "En savoir plus", '<p>Pour en savoir plus sur le traitement de vos données, consultez notre <a href="confidentialite.html">politique de confidentialité</a>.</p>'),
    ])

    # ------------------------------------------------------------ CGU
    legal("cgu.html", "Conditions générales d'utilisation",
          "Les règles d'utilisation du site JE SUIS VÉTO.",
          "Conditions générales d'utilisation du site JE SUIS VÉTO, cabinet vétérinaire ambulant à Kinshasa.", [
        ("objet", "Objet", "<p>Les présentes conditions générales d'utilisation (CGU) définissent les règles d'accès et d'utilisation du site JE SUIS VÉTO. En naviguant sur le site, vous acceptez ces CGU.</p>"),
        ("editeur", "Éditeur", '<p>Le site est édité par JE SUIS VÉTO. Les informations sur l\'éditeur et l\'hébergeur figurent dans les <a href="mentions-legales.html">mentions légales</a>.</p>'),
        ("acces", "Accès au site", "<p>Le site est accessible gratuitement à tout utilisateur disposant d'un accès à Internet. Les frais de connexion restent à sa charge. JE SUIS VÉTO s'efforce de maintenir le site accessible, mais peut l'interrompre pour maintenance ou pour des raisons indépendantes de sa volonté, sans que sa responsabilité puisse être engagée.</p>"),
        ("demandes", "Demandes d'intervention", '''<p>Le formulaire de rendez-vous permet d'envoyer une <strong>demande</strong> d'intervention. L'envoi d'une demande ne constitue pas un rendez-vous confirmé. La date et l'heure sont confirmées par l'équipe de JE SUIS VÉTO après un échange avec vous.</p>
<p>Les conditions applicables aux interventions (tarifs, annulation, déroulement) sont décrites dans les <a href="conditions-intervention.html">conditions d'intervention</a>.</p>'''),
        ("commandes", "Commandes de produits", '<p>Le site présente un catalogue de produits. Il ne permet pas de payer en ligne : les commandes se font sur WhatsApp ou par téléphone, et ne sont définitives qu\'après confirmation par JE SUIS VÉTO. Elles sont régies par les <a href="conditions-vente.html">conditions de vente</a>.</p>'),
        ("urgences", "Urgences", f"<p>Le site et ses formulaires ne sont pas un service d'urgence. En cas d'urgence vitale pour votre animal, appelez-nous directement au {tel}.</p>"),
        ("contenus", "Contenus informatifs", "<p>Les articles et conseils publiés sur le site ont une vocation informative et générale. Ils sont validés par un vétérinaire de l'équipe, mais ne remplacent en aucun cas une consultation, un diagnostic ou un traitement adapté à votre animal.</p>"),
        ("utilisateur", "Engagements de l'utilisateur", "<p>L'utilisateur s'engage à fournir des informations exactes dans les formulaires, à ne pas utiliser le site à des fins illicites ou frauduleuses, à ne pas envoyer de demandes abusives ou au nom d'un tiers sans son accord, et à ne pas porter atteinte au fonctionnement du site.</p>"),
        ("propriete", "Propriété intellectuelle", '<p>Les contenus du site sont protégés. Leur reproduction sans autorisation est interdite (voir les <a href="mentions-legales.html#propriete">mentions légales</a>). Le partage des articles au moyen des boutons de partage prévus à cet effet est autorisé.</p>'),
        ("liens", "Liens externes", "<p>Le site contient des liens vers des sites tiers (WhatsApp, réseaux sociaux, OpenStreetMap). JE SUIS VÉTO n'est pas responsable de leurs contenus ni de leurs pratiques en matière de données personnelles.</p>"),
        ("responsabilite", "Responsabilité", "<p>JE SUIS VÉTO veille à l'exactitude des informations publiées, mais ne peut garantir qu'elles sont exemptes d'erreurs ou à jour en permanence. Sa responsabilité ne saurait être engagée en cas de mauvaise utilisation des informations du site, ni en cas de dommage lié à l'utilisation du réseau Internet.</p>"),
        ("donnees", "Données personnelles", '<p>Le traitement des données collectées par le site est décrit dans la <a href="confidentialite.html">politique de confidentialité</a> et la <a href="cookies.html">politique de cookies</a>.</p>'),
        ("modification", "Modification des CGU", "<p>JE SUIS VÉTO peut modifier les présentes CGU à tout moment. La version applicable est celle en ligne au moment de votre visite.</p>"),
        ("droit", "Droit applicable et litiges", "<p>Les présentes CGU sont soumises au droit de la République démocratique du Congo. En cas de litige, une solution amiable sera recherchée en priorité. À défaut, les juridictions compétentes de Kinshasa seront saisies.</p>"),
        ("contact", "Contact", f"<p>Pour toute question sur ces CGU : {mail} ou {tel}.</p>"),
    ])

    # ------------------------------------------------------------ Conditions d'intervention
    legal("conditions-intervention.html", "Conditions d'intervention",
          "Comment se déroulent nos interventions à domicile et sur site d'élevage.",
          "Conditions générales de service de JE SUIS VÉTO : demande, confirmation, tarifs, paiement, annulation et déroulement des interventions.", [
        ("champ", "Champ d'application", "<p>Les présentes conditions s'appliquent à toutes les interventions réalisées par JE SUIS VÉTO à domicile, sur un site d'élevage ou sur tout autre lieu convenu avec le client.</p>"),
        ("demande", "Demande et confirmation", '''<p>Le client fait sa demande par le <a href="rendez-vous.html">formulaire en ligne</a>, par téléphone ou par WhatsApp. L'équipe le recontacte pour préciser le besoin, communiquer le tarif et confirmer la date et l'heure. L'intervention n'est réservée qu'après cette confirmation.</p>'''),
        ("zones", "Zones et frais de déplacement", f'''<p>Nous intervenons dans les <a href="zones.html">communes desservies</a>. Pour les autres communes, l'intervention est possible selon nos tournées.</p>
<p>Frais de déplacement : {ph("montant ou règle de calcul, par commune ou par distance")}.</p>'''),
        ("tarifs", "Tarifs", f'''<p>Le tarif de l'intervention est communiqué au client avant la confirmation du rendez-vous. Il dépend du service, du nombre d'animaux et du lieu. Pour les éleveurs et les interventions importantes, un devis est établi au préalable.</p>
<p>Les médicaments, vaccins et consommables utilisés sont {ph("inclus ou facturés en supplément")}.</p>
<p>Grille tarifaire : {ph("lien ou tableau des tarifs, en francs congolais et/ou dollars américains")}.</p>'''),
        ("paiement", "Paiement", f'''<p>Moyens de paiement acceptés : {ph("ex. espèces, mobile money (M-Pesa, Orange Money, Airtel Money), virement")}.</p>
<p>Moment du paiement : {ph("ex. à la fin de l'intervention ; acompte pour les interventions sur devis")}. Un reçu est remis au client.</p>'''),
        ("annulation", "Annulation et report", f'''<p>Le client peut annuler ou reporter une intervention en prévenant l'équipe au moins {ph("ex. 12 heures")} à l'avance, par téléphone ou WhatsApp. Une annulation tardive ou une absence au rendez-vous peut entraîner {ph("ex. la facturation des frais de déplacement")}.</p>
<p>JE SUIS VÉTO peut être amené à reporter une intervention (urgence, conditions de circulation, intempéries). Le client est alors prévenu au plus tôt et un nouveau créneau lui est proposé.</p>'''),
        ("deroulement", "Déroulement et conditions d'accès", '''<p>Pour que l'intervention se déroule en sécurité, le client s'engage à :</p>
<ul>
  <li>être présent, ou se faire représenter par un adulte responsable de l'animal ;</li>
  <li>tenir l'animal attaché, enfermé ou maîtrisé à l'arrivée du vétérinaire ;</li>
  <li>prévoir un lieu accessible, propre et suffisamment éclairé ;</li>
  <li>signaler tout comportement agressif ou maladie contagieuse connue ;</li>
  <li>présenter le carnet de santé de l'animal s'il existe.</li>
</ul>
<p>Le vétérinaire peut refuser ou interrompre une intervention si sa sécurité ou celle de l'animal n'est pas assurée.</p>'''),
        ("soins", "Consentement aux soins", "<p>Le vétérinaire informe le client de l'état de l'animal, des soins proposés, de leurs risques et de leur coût. Aucun acte n'est réalisé sans l'accord du client. Lorsque l'état de l'animal nécessite des examens ou une chirurgie impossibles à domicile, le client est orienté vers une structure adaptée.</p>"),
        ("urgences", "Urgences", f"<p>Les urgences sont prises en charge selon la disponibilité de l'équipe. En cas d'urgence, appelez directement le {tel}. Le formulaire en ligne n'est pas adapté aux urgences.</p>"),
        ("responsabilite", "Responsabilité", "<p>Le vétérinaire est tenu à une obligation de moyens : il met en œuvre tous les soins conformes aux connaissances vétérinaires, sans pouvoir garantir la guérison. Le client reste responsable de son animal, notamment des dommages qu'il pourrait causer pendant l'intervention.</p>"),
        ("reclamations", "Réclamations", f"<p>Toute réclamation peut être adressée à {mail} ou au {tel}. Nous nous engageons à y répondre dans les meilleurs délais.</p>"),
        ("droit", "Droit applicable", "<p>Les présentes conditions sont soumises au droit de la République démocratique du Congo. En cas de litige, une solution amiable sera recherchée avant toute action devant les juridictions compétentes de Kinshasa.</p>"),
    ])

    # ------------------------------------------------------------ Conditions de vente
    legal("conditions-vente.html", "Conditions de vente",
          "Comment commander nos produits et comment se passent le paiement et la livraison.",
          "Conditions de vente des produits JE SUIS VÉTO : commande sur WhatsApp, prix, paiement, livraison, produits vétérinaires et retours.", [
        ("champ", "Champ d'application", '<p>Les présentes conditions s\'appliquent à la vente des produits présentés dans le <a href="produits.html">catalogue</a> de JE SUIS VÉTO : aliments pour animaux de compagnie, produits d\'hygiène, produits vétérinaires, aliments pour bétail et accessoires.</p>'),
        ("catalogue", "Catalogue et disponibilité", "<p>Le catalogue en ligne présente les produits proposés. Les photos sont non contractuelles. La disponibilité de chaque produit est confirmée au moment de la commande.</p>"),
        ("commande", "Commande", f'''<p>Le site ne propose pas de paiement en ligne. Pour commander, le client clique sur « Commander » : la conversation s'ouvre sur le compte WhatsApp Business de JE SUIS VÉTO avec un message prérempli. Il peut aussi nous contacter au {tel}.</p>
<p>La commande est définitive lorsque JE SUIS VÉTO a confirmé au client le prix, la disponibilité, le mode de paiement et les modalités de livraison ou de retrait, et que le client a accepté ces éléments.</p>'''),
        ("prix", "Prix", f"<p>Les prix sont communiqués sur demande et confirmés avant chaque commande, en {ph('devise : francs congolais et/ou dollars américains')}. Les frais de livraison éventuels sont indiqués séparément.</p>"),
        ("paiement", "Paiement", f"<p>Moyens de paiement acceptés : {ph('ex. espèces, mobile money (M-Pesa, Orange Money, Airtel Money)')}. Moment du paiement : {ph('ex. à la livraison, ou à la commande pour les produits commandés spécialement')}. Un reçu est remis au client.</p>"),
        ("livraison", "Livraison et retrait", f"<p>Livraison : {ph('communes desservies, délais et frais de livraison')}. Retrait : {ph('lieu et horaires de retrait, s’il y en a')}. Le client vérifie la commande à la réception et signale immédiatement tout produit manquant ou endommagé.</p>"),
        ("veterinaire", "Produits vétérinaires", "<p>Certains produits vétérinaires (médicaments, antiparasitaires, vermifuges…) ne sont délivrés qu'après l'avis d'un vétérinaire de l'équipe. Celui-ci peut demander des informations sur l'animal (espèce, poids, âge, état de santé) ou proposer une consultation. JE SUIS VÉTO peut refuser une commande si le produit ne convient pas à l'animal. Les conseils d'utilisation donnés doivent être respectés.</p>"),
        ("retours", "Retours et réclamations", f"<p>Retours acceptés : {ph('conditions de retour ou d’échange, ex. produit non ouvert sous 48 h')}. Pour des raisons d'hygiène et de sécurité, les produits vétérinaires et les aliments ouverts ne sont ni repris ni échangés. Toute réclamation peut être adressée à {mail} ou au {tel}.</p>"),
        ("donnees", "Données personnelles", '<p>Les informations échangées pour une commande (nom, téléphone, adresse de livraison) servent uniquement à la traiter. Voir la <a href="confidentialite.html">politique de confidentialité</a>.</p>'),
        ("droit", "Droit applicable", "<p>Les présentes conditions sont soumises au droit de la République démocratique du Congo. En cas de litige, une solution amiable sera recherchée avant toute action devant les juridictions compétentes de Kinshasa.</p>"),
    ])

    # ------------------------------------------------------------ FAQ
    FAQ = [
        ("Rendez-vous", [
            ("Comment demander une intervention ?", 'Remplissez le <a href="rendez-vous.html">formulaire de rendez-vous</a>, appelez-nous ou écrivez-nous sur WhatsApp. Notre équipe vous recontacte pour organiser la visite.'),
            ("Ma demande en ligne vaut-elle rendez-vous ?", "Non. L'envoi du formulaire est une demande. Le rendez-vous est confirmé lorsque notre équipe vous rappelle et convient avec vous d'une date et d'une heure."),
            ("Sous quel délai suis-je recontacté ?", f"Nous vous recontactons en général sous {ph('délai de réponse, ex. 24 heures ouvrées')}."),
            ("Que faire en cas d'urgence ?", f"N'utilisez pas le formulaire : appelez-nous directement au {tel}."),
            ("Puis-je annuler ou déplacer un rendez-vous ?", 'Oui, prévenez-nous le plus tôt possible par téléphone ou WhatsApp. Voir nos <a href="conditions-intervention.html#annulation">conditions d\'intervention</a>.'),
        ]),
        ("Services", [
            ("Quels animaux soignez-vous ?", "Les animaux de compagnie (chiens, chats, lapins…) et les animaux d'élevage (volailles, chèvres, moutons, porcs, bovins)."),
            ("Que peut faire un vétérinaire à domicile ?", 'Consultations, vaccinations, déparasitage, soins courants, suivi sanitaire et conseils. Si votre animal a besoin d\'examens ou d\'une chirurgie impossibles à domicile, nous vous orientons vers une structure adaptée. Voir <a href="services.html">nos services</a>.'),
            ("Accompagnez-vous les éleveurs ?", 'Oui : visites sur site, suivi sanitaire, vaccination, biosécurité et formations. Nous proposons aussi des <a href="partenariats.html">partenariats</a> aux élevages.'),
            ("Proposez-vous du dressage ?", "Oui, des séances d'éducation et de dressage pour chiens de tous âges, à domicile."),
        ]),
        ("Tarifs et paiement", [
            ("Combien coûte une intervention ?", "Le tarif dépend du service, du nombre d'animaux et du lieu. Il vous est communiqué avant la confirmation du rendez-vous."),
            ("Comment puis-je payer ?", f"{ph('moyens de paiement, ex. espèces, mobile money')}. Un reçu vous est remis."),
        ]),
        ("Produits et commandes", [
            ("Quels produits vendez-vous ?", 'Des aliments pour chiens et chats, des shampoings et produits d\'hygiène, des produits vétérinaires, des aliments pour bétail et des accessoires. Voir le <a href="produits.html">catalogue</a>.'),
            ("Comment commander un produit ?", "Cliquez sur « Commander » sous le produit : WhatsApp s'ouvre avec un message déjà rédigé. Indiquez la quantité et envoyez-le. Notre équipe vous confirme le prix, la disponibilité et la livraison."),
            ("Puis-je payer en ligne ?", "Non. Le paiement se fait directement avec notre équipe, selon les moyens convenus lors de la commande."),
            ("Livrez-vous ?", f"{ph('zones, délais et frais de livraison')}"),
            ("Faut-il une ordonnance pour les produits vétérinaires ?", 'Certains produits ne sont délivrés qu\'après avis d\'un vétérinaire de l\'équipe. Voir nos <a href="conditions-vente.html#veterinaire">conditions de vente</a>.'),
        ]),
        ("Zones", [
            ("Intervenez-vous dans ma commune ?", 'Consultez la <a href="zones.html">liste des zones desservies</a>. Si votre commune n\'y figure pas, contactez-nous : nous étudions chaque demande.'),
        ]),
        ("Données personnelles", [
            ("Que faites-vous de mes informations ?", 'Elles servent uniquement à traiter votre demande et à vous recontacter. Elles ne sont jamais vendues. Voir notre <a href="confidentialite.html">politique de confidentialité</a>.'),
        ]),
    ]
    faq_html = ""
    for group, items in FAQ:
        faq_html += f'<h2 class="faq-group">{group}</h2>'
        faq_html += "".join(f'<details class="faq-item"><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in items)
    faq = simple_head("Questions fréquentes", "Les réponses aux questions qu'on nous pose le plus souvent.", "FAQ") + f'''
<section class="section doc-body">
  <div class="container" style="max-width:860px">
    {faq_html}
  </div>
</section>
'''
    write("faq.html", "Questions fréquentes — JE SUIS VÉTO", "Questions fréquentes sur les soins vétérinaires à domicile de JE SUIS VÉTO : rendez-vous, urgences, tarifs, zones, animaux soignés.", faq)

    # ------------------------------------------------------------ Plan du site
    groups = [
        ("Le cabinet", [("index.html", "Accueil"), ("a-propos.html", "À propos"), ("equipe.html", "Notre équipe"), ("fondateur.html", "Le fondateur"), ("partenariats.html", "Partenariats")]),
        ("Services", [("services.html", "Nos services"), ("rendez-vous.html", "Prendre rendez-vous"), ("zones.html", "Zones d'intervention"), ("conditions-intervention.html", "Conditions d'intervention")]),
        ("Produits", [("produits.html", "Nos produits"), ("conditions-vente.html", "Conditions de vente")]),
        ("Ressources", [("conseils.html", "Conseils et actualités"), ("activites.html", "Nos activités"), ("faq.html", "Questions fréquentes"), ("contact.html", "Contact")]),
        ("Informations légales", [("mentions-legales.html", "Mentions légales"), ("cgu.html", "Conditions générales d'utilisation"), ("confidentialite.html", "Politique de confidentialité"), ("cookies.html", "Politique de cookies")]),
    ]
    plan = simple_head("Plan du site", "Toutes les pages du site JE SUIS VÉTO.", "Plan du site") + '<section class="section doc-body"><div class="container"><div class="grid grid-4">'
    for g, links in groups:
        plan += f'<div class="sitemap-col"><h3>{g}</h3><ul class="sitemap-list">' + "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in links) + "</ul></div>"
    plan += "</div></div></section>"
    write("plan-du-site.html", "Plan du site — JE SUIS VÉTO", "Plan du site JE SUIS VÉTO : toutes les pages.", plan)

    # ------------------------------------------------------------ 404
    p404 = f'''<section class="section error-page">
  <div class="container text-center">
    <div class="error-code">4{I("paw")}4</div>
    <h1>Page introuvable</h1>
    <p class="muted" style="max-width:520px;margin:0 auto 1.8rem">Cette page n'existe pas ou a été déplacée. Pas d'inquiétude, voici de quoi retrouver votre chemin.</p>
    <div class="hero-actions" style="justify-content:center">
      <a href="index.html" class="btn btn--primary">Retour à l'accueil</a>
      <a href="rendez-vous.html" class="btn btn--ghost">Prendre rendez-vous</a>
      <a href="plan-du-site.html" class="btn btn--ghost">Plan du site</a>
    </div>
  </div>
</section>
'''
    write("404.html", "Page introuvable — JE SUIS VÉTO", "Cette page n'existe pas.", p404)
    path = os.path.join(OUT, "404.html")
    html = open(path, encoding="utf-8").read().replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1)
    open(path, "w", encoding="utf-8").write(html)

    # ------------------------------------------------------------ sitemap.xml + robots.txt
    pages = ["index.html", "a-propos.html", "services.html", "rendez-vous.html", "equipe.html", "conseils.html",
             "article.html", "activites.html", "zones.html", "partenariats.html", "contact.html", "faq.html",
             "conditions-intervention.html", "mentions-legales.html", "cgu.html", "confidentialite.html",
             "cookies.html", "plan-du-site.html", "produits.html", "conditions-vente.html", "fondateur.html"]
    urls = "".join(
        f'  <url><loc>{DOMAIN}/{"" if p == "index.html" else p}</loc><lastmod>2026-12-04</lastmod><priority>{"1.0" if p == "index.html" else "0.8" if p in ("services.html", "rendez-vous.html", "produits.html") else "0.5"}</priority></url>\n'
        for p in pages)
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(
        f"User-agent: *\nAllow: /\nDisallow: /404.html\n\nSitemap: {DOMAIN}/sitemap.xml\n")
