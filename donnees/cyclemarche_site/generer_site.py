#!/usr/bin/env python3
"""Génère le site web local CycleMarché (HTML statique, API JSON et page dynamique JS).

Usage :
    python3 donnees/cyclemarche_site/generer_site.py
"""

from html import escape
import json
from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parent
WWW = ROOT / "www"


PRODUITS = [
    # Page 1 (5 produits)
    {
        "slug": "vae-urbain-city-28",
        "sku": "VAE-URB-01",
        "nom": "VAE Urbain City 28",
        "marque": "CycleMarche",
        "categorie": "VAE",
        "prix_ttc": 1680.00,
        "prix_barre": 1820.00,
        "promo": "-8%",
        "stock": "En stock",
        "note": 4.6,
        "poids_kg": 21.5,
        "autonomie_km": 85,
        "garantie_ans": 2,
    },
    {
        "slug": "vae-tout-chemin-explorer",
        "sku": "VAE-VTC-02",
        "nom": "VAE Tout-Chemin Explorer",
        "marque": "CycleMarche",
        "categorie": "VAE",
        "prix_ttc": 2340.00,
        "prix_barre": None,
        "promo": None,
        "stock": "En stock",
        "note": 4.8,
        "poids_kg": 23.0,
        "autonomie_km": 110,
        "garantie_ans": 3,
    },
    {
        "slug": "vae-cargo-famille-longtail",
        "sku": "VAE-CARGO-01",
        "nom": "VAE Cargo Famille Longtail",
        "marque": "NordCycle",
        "categorie": "VAE",
        "prix_ttc": 3290.00,
        "prix_barre": 3550.00,
        "promo": "-7%",
        "stock": "En stock",
        "note": 4.9,
        "poids_kg": 31.2,
        "autonomie_km": 95,
        "garantie_ans": 3,
    },
    {
        "slug": "casque-urbain-led",
        "sku": "ACC-CAS-01",
        "nom": "Casque Urbain LED",
        "marque": "SafeRide",
        "categorie": "Accessoire",
        "prix_ttc": 72.00,
        "prix_barre": None,
        "promo": None,
        "stock": "En stock",
        "note": None,
        "poids_kg": 0.34,
        "autonomie_km": None,
        "garantie_ans": 2,
    },
    {
        "slug": "antivol-u-haute-securite",
        "sku": "ACC-ANT-02",
        "nom": "Antivol U Haute Securite",
        "marque": "SteelLock",
        "categorie": "Accessoire",
        "prix_ttc": 89.00,
        "prix_barre": 99.00,
        "promo": "-10%",
        "stock": "Rupture",
        "note": 4.5,
        "poids_kg": 1.45,
        "autonomie_km": None,
        "garantie_ans": 5,
    },
    # Page 2 (5 produits)
    {
        "slug": "vae-pliant-metro-compact",
        "sku": "VAE-PLI-01",
        "nom": "VAE Pliant Metro Compact",
        "marque": "CycleMarche",
        "categorie": "VAE",
        "prix_ttc": 1590.00,
        "prix_barre": None,
        "promo": None,
        "stock": "En stock",
        "note": 4.4,
        "poids_kg": 17.8,
        "autonomie_km": 65,
        "garantie_ans": 2,
    },
    {
        "slug": "velo-ville-classique-7v",
        "sku": "VEL-VIL-01",
        "nom": "Velo Ville Classique 7V",
        "marque": "LoireCycles",
        "categorie": "Velo Classique",
        "prix_ttc": 599.00,
        "prix_barre": 649.00,
        "promo": "-8%",
        "stock": "En stock",
        "note": 4.3,
        "poids_kg": 14.2,
        "autonomie_km": None,
        "garantie_ans": 2,
    },
    {
        "slug": "velo-gravel-aventure",
        "sku": "VEL-GRA-02",
        "nom": "Velo Gravel Aventure",
        "marque": "AlpinBike",
        "categorie": "Velo Classique",
        "prix_ttc": 1220.00,
        "prix_barre": None,
        "promo": None,
        "stock": "En stock",
        "note": 4.7,
        "poids_kg": 10.6,
        "autonomie_km": None,
        "garantie_ans": 3,
    },
    {
        "slug": "sacoche-etanche-20l",
        "sku": "ACC-SAC-03",
        "nom": "Sacoche Etanche 20L",
        "marque": "RainPack",
        "categorie": "Accessoire",
        "prix_ttc": 69.00,
        "prix_barre": None,
        "promo": None,
        "stock": "En stock",
        "note": 4.2,
        "poids_kg": 0.85,
        "autonomie_km": None,
        "garantie_ans": 2,
    },
    {
        "slug": "batterie-lithium-500wh",
        "sku": "BAT-500-01",
        "nom": "Batterie Lithium 500Wh",
        "marque": "VoltPack",
        "categorie": "Batterie & Charge",
        "prix_ttc": 575.00,
        "prix_barre": 620.00,
        "promo": "-7%",
        "stock": "Rupture",
        "note": None,
        "poids_kg": 2.9,
        "autonomie_km": 90,
        "garantie_ans": 2,
    },
    # Page 3 (5 produits)
    {
        "slug": "vae-sport-route-carbon",
        "sku": "CM-VAE-05",
        "nom": "VAE Sport Route Carbon",
        "marque": "AlpinBike",
        "categorie": "VAE",
        "prix_ttc": 2990.00,
        "prix_barre": None,
        "promo": None,
        "stock": "En stock",
        "note": 4.8,
        "poids_kg": 15.4,
        "autonomie_km": 120,
        "garantie_ans": 3,
    },
    {
        "slug": "chargeur-rapide-4a",
        "sku": "BAT-CHG-02",
        "nom": "Chargeur Rapide 4A",
        "marque": "VoltPack",
        "categorie": "Batterie & Charge",
        "prix_ttc": 119.00,
        "prix_barre": None,
        "promo": None,
        "stock": "En stock",
        "note": 4.6,
        "poids_kg": 0.72,
        "autonomie_km": None,
        "garantie_ans": 2,
    },
    {
        "slug": "pompe-pied-manometre",
        "sku": "ACC-POM-04",
        "nom": "Pompe Pied Manometre",
        "marque": "AtelierPro",
        "categorie": "Accessoire",
        "prix_ttc": 44.00,
        "prix_barre": 49.00,
        "promo": "-10%",
        "stock": "En stock",
        "note": 4.4,
        "poids_kg": 1.2,
        "autonomie_km": None,
        "garantie_ans": 2,
    },
    {
        "slug": "eclairage-avant-800-lumens",
        "sku": "CM-ACC-08",
        "nom": "Eclairage Avant 800 Lumens",
        "marque": "SafeRide",
        "categorie": "Accessoire",
        "prix_ttc": 54.00,
        "prix_barre": None,
        "promo": None,
        "stock": "Rupture",
        "note": 4.1,
        "poids_kg": 0.18,
        "autonomie_km": None,
        "garantie_ans": 2,
    },
    {
        "slug": "velo-fixie-urbain-mono",
        "sku": "CM-VEL-09",
        "nom": "Velo Fixie Urbain Mono",
        "marque": "LoireCycles",
        "categorie": "Velo Classique",
        "prix_ttc": 460.00,
        "prix_barre": 510.00,
        "promo": "-10%",
        "stock": "En stock",
        "note": None,
        "poids_kg": 10.9,
        "autonomie_km": None,
        "garantie_ans": 2,
    },
]


OFFRES_DYNAMIQUES = [
    {"id": "OF-01", "titre": "Pack VAE Urbain City + Casque LED", "categorie": "VAE", "prix_ttc": 1699.00, "remise_pct": 10, "ville": "Lyon"},
    {"id": "OF-02", "titre": "VAE Cargo Famille Edition Printemps", "categorie": "VAE", "prix_ttc": 3150.00, "remise_pct": 12, "ville": "Bordeaux"},
    {"id": "OF-03", "titre": "Lot 2 Sacoches Etanches 20L", "categorie": "Accessoire", "prix_ttc": 115.00, "remise_pct": 15, "ville": "Nantes"},
    {"id": "OF-04", "titre": "Batterie 500Wh + Chargeur Rapide", "categorie": "Batterie & Charge", "prix_ttc": 640.00, "remise_pct": 8, "ville": "Lille"},
    {"id": "OF-05", "titre": "Velo Gravel Aventure Destockage", "categorie": "Velo Classique", "prix_ttc": 1090.00, "remise_pct": 11, "ville": "Marseille"},
    {"id": "OF-06", "titre": "Antivol U + Cable Acier", "categorie": "Accessoire", "prix_ttc": 95.00, "remise_pct": 9, "ville": "Lyon"},
    {"id": "OF-07", "titre": "VAE Pliant Metro + Housse Transport", "categorie": "VAE", "prix_ttc": 1520.00, "remise_pct": 7, "ville": "Nantes"},
    {"id": "OF-08", "titre": "VAE Tout-Chemin Explorer Reconditionne", "categorie": "VAE", "prix_ttc": 1990.00, "remise_pct": 15, "ville": "Bordeaux"},
    {"id": "OF-09", "titre": "Kit Securite Nocturne (Casque + 800 lm)", "categorie": "Accessoire", "prix_ttc": 108.00, "remise_pct": 14, "ville": "Lille"},
    {"id": "OF-10", "titre": "Velo Ville Classique 7V + Panier", "categorie": "Velo Classique", "prix_ttc": 580.00, "remise_pct": 10, "ville": "Marseille"},
    {"id": "OF-11", "titre": "Chargeur Rapide 4A Offre Atelier", "categorie": "Batterie & Charge", "prix_ttc": 99.00, "remise_pct": 17, "ville": "Lyon"},
    {"id": "OF-12", "titre": "Pompe Pied Manometre Serie Pro", "categorie": "Accessoire", "prix_ttc": 39.00, "remise_pct": 11, "ville": "Bordeaux"},
]


STYLE_CSS = """\
:root {
  --navy: #12355b;
  --teal: #08736e;
  --bg: #f8fafc;
  --card: #ffffff;
  --border: #d5dfeb;
  --muted: #52657a;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: Arial, sans-serif;
  background: var(--bg);
  color: #17233a;
  line-height: 1.5;
}
header {
  background: var(--navy);
  color: #ffffff;
  padding: 18px 32px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
}
header a { color: #dbeafe; text-decoration: none; margin-left: 18px; font-weight: bold; }
header a:hover { color: #ffffff; text-decoration: underline; }
.brand { font-size: 1.3rem; font-weight: bold; color: #ffffff; margin: 0; }
main { max-width: 1020px; margin: 28px auto; padding: 0 20px 48px; }
h1, h2 { color: var(--navy); }
.grille {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
  gap: 18px;
  margin-top: 18px;
}
.produit, .offre-card, .fiche {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 16px 18px;
}
.badge-promo {
  display: inline-block;
  background: #fef3c7;
  color: #92400e;
  font-size: 0.8rem;
  font-weight: bold;
  padding: 2px 8px;
  border-radius: 4px;
  margin-left: 8px;
}
.prix-bloc { margin: 10px 0; }
.prix-actuel { font-size: 1.25rem; font-weight: bold; color: var(--teal); }
.prix-barre { text-decoration: line-through; color: var(--muted); margin-right: 10px; }
.stock { font-size: 0.9rem; font-weight: bold; }
.stock.disponible { color: #08736e; }
.stock.rupture { color: #b91c1c; }
.meta { color: var(--muted); font-size: 0.9rem; }
.pagination {
  margin-top: 26px;
  display: flex;
  gap: 14px;
  align-items: center;
}
.pagination a, button {
  background: var(--navy);
  color: #ffffff;
  border: none;
  padding: 8px 16px;
  border-radius: 6px;
  text-decoration: none;
  cursor: pointer;
  font-size: 0.95rem;
}
button:disabled { background: #94a3b8; cursor: not-allowed; }
.barre-filtres {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
  margin: 16px 0;
  padding: 14px;
  background: #eaf0f7;
  border-radius: 8px;
}
.barre-filtres input, .barre-filtres select {
  padding: 8px 10px;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 0.95rem;
}
table.specs { width: 100%; border-collapse: collapse; margin-top: 14px; }
table.specs th, table.specs td {
  text-align: left;
  padding: 8px 10px;
  border-bottom: 1px solid var(--border);
}
"""


OFFRES_JS = """\
(() => {
  const conteneur = document.getElementById("liste-offres");
  const compteur = document.getElementById("compteur-offres");
  const champRecherche = document.getElementById("recherche");
  const selectCat = document.getElementById("filtre-categorie");
  const btnPlus = document.getElementById("btn-charger-plus");

  let toutesOffres = [];
  let limite = 6;

  function formaterPrix(val) {
    return val.toFixed(2).replace(".", ",") + " €";
  }

  function afficher() {
    const requete = champRecherche.value.trim().toLowerCase();
    const cat = selectCat.value;

    const filtrees = toutesOffres.filter((o) => {
      const okCat = cat === "Toutes" || o.categorie === cat;
      const okTexte = !requete || o.titre.toLowerCase().includes(requete) || o.ville.toLowerCase().includes(requete);
      return okCat && okTexte;
    });

    const visibles = filtrees.slice(0, limite);
    compteur.textContent = `${visibles.length} offre(s) affichée(s) sur ${filtrees.length}`;

    if (visibles.length === 0) {
      conteneur.innerHTML = '<p class="aucun-resultat">Aucune offre ne correspond aux critères.</p>';
    } else {
      conteneur.innerHTML = visibles.map((o) => `
        <article class="offre-card" data-id="${o.id}" data-categorie="${o.categorie}">
          <h3>${o.titre}</h3>
          <p class="meta">Catégorie : <span class="offre-cat">${o.categorie}</span> · Agence : <span class="offre-ville">${o.ville}</span></p>
          <p class="prix-bloc">
            <span class="prix-actuel">${formaterPrix(o.prix_ttc)}</span>
            <span class="badge-promo">-${o.remise_pct}%</span>
          </p>
        </article>
      `).join("");
    }

    if (visibles.length >= filtrees.length) {
      btnPlus.disabled = true;
      btnPlus.textContent = "Toutes les offres sont affichées";
    } else {
      btnPlus.disabled = false;
      btnPlus.textContent = "Charger plus d'offres";
    }
  }

  btnPlus.addEventListener("click", () => {
    limite += 6;
    afficher();
  });

  champRecherche.addEventListener("input", () => {
    limite = 12;
    afficher();
  });

  selectCat.addEventListener("change", () => {
    limite = 12;
    afficher();
  });

  // Délai réaliste de 250 ms pour illustrer l'attente du DOM dynamique
  setTimeout(() => {
    fetch("/api/offres.json")
      .then((res) => res.json())
      .then((data) => {
        toutesOffres = data.offres;
        afficher();
      })
      .catch(() => {
        conteneur.innerHTML = '<p class="erreur">Erreur de chargement des offres.</p>';
      });
  }, 250);
})();
"""


ROBOTS_TXT = """\
User-agent: *
Allow: /
Allow: /catalogue.html
Allow: /produit/
Allow: /offres-dynamiques.html
Allow: /api/
Disallow: /admin/
"""


def formater_prix_fr(valeur: float) -> str:
    entier, dec = f"{valeur:.2f}".split(".")
    if len(entier) > 3:
        entier = f"{entier[:-3]} {entier[-3:]}"
    return f"{entier},{dec} €"


def page_html(titre: str, corps: str, extra_scripts: str = "") -> str:
    return f"""\
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(titre)} | CycleMarché</title>
  <link rel="stylesheet" href="/assets/style.css">
</head>
<body>
  <header>
    <p class="brand">CycleMarché</p>
    <nav>
      <a href="/">Accueil</a>
      <a href="/catalogue.html">Catalogue (HTML statique)</a>
      <a href="/offres-dynamiques.html">Offres flash (JavaScript)</a>
      <a href="/api/catalogue.json">API JSON</a>
    </nav>
  </header>
  <main>
{corps}
  </main>
  {extra_scripts}
</body>
</html>
"""


def rendre_carte_produit(p: dict) -> str:
    cls_stock = "disponible" if p["stock"] == "En stock" else "rupture"
    barre_html = (
        f'<span class="prix-barre">{formater_prix_fr(p["prix_barre"])}</span>'
        if p["prix_barre"] is not None
        else ""
    )
    promo_html = (
        f'<span class="badge-promo">{escape(p["promo"])}</span>'
        if p["promo"] is not None
        else ""
    )
    note_html = (
        f'<p class="note-client">Note : {p["note"]:.1f} / 5</p>'
        if p["note"] is not None
        else ""
    )
    return f"""\
      <article class="produit" data-sku="{escape(p['sku'])}" data-categorie="{escape(p['categorie'])}">
        <h2><a href="/produit/{escape(p['slug'])}.html">{escape(p['nom'])}</a></h2>
        <p class="meta">Marque : <span class="marque">{escape(p['marque'])}</span> · Réf. {escape(p['sku'])}</p>
        <div class="prix-bloc">
          {barre_html}<span class="prix-actuel">{formater_prix_fr(p['prix_ttc'])}</span>{promo_html}
        </div>
        <p class="stock {cls_stock}">{escape(p['stock'])}</p>
        {note_html}
      </article>"""


def generer() -> None:
    if WWW.exists():
        shutil.rmtree(WWW)
    (WWW / "assets").mkdir(parents=True)
    (WWW / "api").mkdir(parents=True)
    (WWW / "produit").mkdir(parents=True)

    (WWW / "assets" / "style.css").write_text(STYLE_CSS, encoding="utf-8", newline="\n")
    (WWW / "assets" / "offres.js").write_text(OFFRES_JS, encoding="utf-8", newline="\n")
    (WWW / "robots.txt").write_text(ROBOTS_TXT, encoding="utf-8", newline="\n")

    # Accueil
    accueil_corps = """\
    <h1>Portail CycleMarché — Environnement de cours</h1>
    <p>Site local reproductible dédié aux travaux pratiques de web scraping (<code>requests</code>, <code>BeautifulSoup</code> et <code>Playwright</code>).</p>
    <div class="grille">
      <div class="fiche">
        <h2>Catalogue HTML statique</h2>
        <p>15 produits répartis sur 3 pages HTML paginées, avec fiches techniques détaillées.</p>
        <p><a href="/catalogue.html">Ouvrir le catalogue</a></p>
      </div>
      <div class="fiche">
        <h2>Offres flash dynamiques (JS)</h2>
        <p>12 offres injectées côté client en JavaScript, avec filtres interactifs et bouton « Charger plus ».</p>
        <p><a href="/offres-dynamiques.html">Ouvrir les offres flash</a></p>
      </div>
      <div class="fiche">
        <h2>Points d'accès API JSON</h2>
        <p>Données structurées en JSON : <code>/api/catalogue.json</code>, <code>/api/produits?categorie=VAE</code> et <code>/export-partenaire</code>.</p>
        <p><a href="/api/catalogue.json">Voir /api/catalogue.json</a></p>
      </div>
    </div>"""
    (WWW / "index.html").write_text(page_html("Accueil", accueil_corps), encoding="utf-8", newline="\n")

    # 3 pages catalogue statique (5 produits par page)
    noms_pages = ["catalogue.html", "catalogue-page-2.html", "catalogue-page-3.html"]
    for idx, nom_fichier in enumerate(noms_pages):
        debut = idx * 5
        lot = PRODUITS[debut : debut + 5]
        cartes = "\n".join(rendre_carte_produit(p) for p in lot)

        liens_nav = []
        if idx > 0:
            liens_nav.append(f'<a class="precedent" href="/{noms_pages[idx - 1]}">Précédent</a>')
        liens_nav.append(f'<span class="page-courante">Page {idx + 1} / {len(noms_pages)}</span>')
        if idx < len(noms_pages) - 1:
            liens_nav.append(f'<a class="suivant" href="/{noms_pages[idx + 1]}">Suivant</a>')

        corps = f"""\
    <h1>Catalogue produits — Page {idx + 1}</h1>
    <p class="meta">Prix publics TTC affichés sur CycleMarché (5 articles par page).</p>
    <section class="grille">
{cartes}
    </section>
    <nav class="pagination" aria-label="Pagination du catalogue">
      {' '.join(liens_nav)}
    </nav>"""
        (WWW / nom_fichier).write_text(
            page_html(f"Catalogue — Page {idx + 1}", corps),
            encoding="utf-8",
            newline="\n",
        )

    # Fiches produit détaillées
    for p in PRODUITS:
        autonomie_txt = f"{p['autonomie_km']} km" if p["autonomie_km"] is not None else "Non applicable"
        corps = f"""\
    <p><a href="/catalogue.html">← Retour au catalogue</a></p>
    <article class="fiche" data-sku="{escape(p['sku'])}">
      <h1>{escape(p['nom'])}</h1>
      <p class="meta">Marque : {escape(p['marque'])} · Catégorie : {escape(p['categorie'])} · SKU : {escape(p['sku'])}</p>
      <p class="prix-bloc"><span class="prix-actuel">{formater_prix_fr(p['prix_ttc'])}</span></p>
      <p class="stock">{escape(p['stock'])}</p>
      <h2>Caractéristiques techniques</h2>
      <table class="specs">
        <tbody>
          <tr><th>Poids</th><td data-spec="poids">{p['poids_kg']} kg</td></tr>
          <tr><th>Autonomie</th><td data-spec="autonomie">{autonomie_txt}</td></tr>
          <tr><th>Garantie</th><td data-spec="garantie">{p['garantie_ans']} ans</td></tr>
        </tbody>
      </table>
    </article>"""
        (WWW / "produit" / f"{p['slug']}.html").write_text(
            page_html(p["nom"], corps),
            encoding="utf-8",
            newline="\n",
        )

    # Page offres dynamiques (vide dans le HTML brut, remplie par /assets/offres.js)
    offres_corps = """\
    <h1>Offres flash en ligne</h1>
    <p class="meta">Cette page charge ses offres en JavaScript depuis <code>/api/offres.json</code>.</p>
    <div class="barre-filtres">
      <label for="recherche">Recherche :</label>
      <input id="recherche" type="search" aria-label="Rechercher un modèle" placeholder="Ex. Cargo, Lyon...">
      <label for="filtre-categorie">Catégorie :</label>
      <select id="filtre-categorie" aria-label="Catégorie">
        <option value="Toutes">Toutes</option>
        <option value="VAE">VAE</option>
        <option value="Velo Classique">Velo Classique</option>
        <option value="Accessoire">Accessoire</option>
        <option value="Batterie & Charge">Batterie &amp; Charge</option>
      </select>
    </div>
    <p id="compteur-offres" class="meta">Chargement...</p>
    <section id="liste-offres" class="grille">
      <p class="chargement">Chargement des offres en cours...</p>
    </section>
    <div class="pagination">
      <button id="btn-charger-plus" type="button">Charger plus d'offres</button>
    </div>"""
    (WWW / "offres-dynamiques.html").write_text(
        page_html("Offres flash", offres_corps, extra_scripts='<script src="/assets/offres.js"></script>'),
        encoding="utf-8",
        newline="\n",
    )

    # API JSON statiques
    (WWW / "api" / "catalogue.json").write_text(
        json.dumps({"site": "CycleMarche", "devise": "EUR", "produits": PRODUITS}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    (WWW / "api" / "offres.json").write_text(
        json.dumps({"site": "CycleMarche", "offres": OFFRES_DYNAMIQUES}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )


if __name__ == "__main__":
    generer()
    nb = sum(1 for p in WWW.rglob("*") if p.is_file())
    print(f"Site CycleMarché généré dans {WWW} ({nb} fichiers)")
