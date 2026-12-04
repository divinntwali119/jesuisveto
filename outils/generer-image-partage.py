# -*- coding: utf-8 -*-
"""Crée l'image d'aperçu affichée quand on partage le lien du site
(WhatsApp, Facebook, LinkedIn, X…) : assets/img/partage.jpg, 1200 × 630 px.
Lancer : python3 outils/generer-image-partage.py"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "partage.jpg")

W, H, S = 1200, 630, 2          # dessin en 2x puis réduction (bords nets)
G900, G700, G500 = (15, 61, 42), (27, 122, 79), (52, 168, 115)
WHITE, MINT = (255, 255, 255), (198, 235, 214)

FONT_DIR = "/usr/share/fonts/julietaula-montserrat-fonts/"
def font(style, size):
    return ImageFont.truetype(FONT_DIR + f"Montserrat-{style}.otf", size * S)

img = Image.new("RGB", (W * S, H * S), G900)
d = ImageDraw.Draw(img)

# Bande verte discrète à droite
d.rectangle([W * S - 18 * S, 0, W * S, H * S], fill=G500)

# Logo : carré arrondi vert + patte blanche
x0, y0, box = 96 * S, 96 * S, 120 * S
d.rounded_rectangle([x0, y0, x0 + box, y0 + box], radius=30 * S, fill=G700)
cx, cy = x0 + box / 2, y0 + box / 2
def oval(x, y, rx, ry):          # coordonnées relatives au centre, en px 1x
    d.ellipse([cx + (x - rx) * S, cy + (y - ry) * S, cx + (x + rx) * S, cy + (y + ry) * S], fill=WHITE)
for x, y in ((-26, -10), (-10, -26), (10, -26), (26, -10)):   # doigts
    oval(x, y, 9, 11)
oval(0, 16, 25, 20)                                           # coussinet

# Textes
tx = 96 * S
d.text((tx + box + 34 * S, y0 + 22 * S), "JE SUIS", font=font("Bold", 40), fill=WHITE)
d.text((tx + box + 34 * S, y0 + 62 * S), "VÉTO", font=font("Bold", 52), fill=MINT)

d.text((tx, 300 * S), "Vétérinaire à domicile", font=font("Bold", 64), fill=WHITE)
d.text((tx, 380 * S), "à Kinshasa", font=font("Bold", 64), fill=WHITE)

d.text((tx, 490 * S), "Consultations  ·  Vaccins  ·  Suivi des élevages  ·  Produits",
       font=font("Regular", 28), fill=MINT)

img = img.resize((W, H), Image.LANCZOS)
img.save(OUT, "JPEG", quality=88, optimize=True, progressive=True)
print("OK", OUT, os.path.getsize(OUT) // 1024, "Ko")
