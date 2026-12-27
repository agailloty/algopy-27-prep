#!/usr/bin/env python3
"""Génère le site statique fc26-players dans dist/ à partir de data/fc26_top500.csv.

Usage :
    python3 build.py
    python3 build.py --kaggle-zip /chemin/vers/fc26.zip
"""

from __future__ import annotations

import argparse
import csv
from html import escape
import io
import json
from pathlib import Path
import shutil
import zipfile


SITE_DIR = Path(__file__).resolve().parent
CSV_COMPACT = SITE_DIR / "data" / "fc26_top500.csv"
OUT_DIR = SITE_DIR / "dist"
TOP_STATIQUE = 500
PER_PAGE = 50

KEEP_COLS = [
    "player_id",
    "short_name",
    "long_name",
    "player_positions",
    "overall",
    "potential",
    "value_eur",
    "wage_eur",
    "release_clause_eur",
    "age",
    "height_cm",
    "weight_kg",
    "league_name",
    "club_name",
    "nationality_name",
    "preferred_foot",
    "weak_foot",
    "skill_moves",
    "pace",
    "shooting",
    "passing",
    "dribbling",
    "defending",
    "physic",
    "player_traits",
]


def to_int(val: str) -> int | None:
    if val is None or str(val).strip() == "":
        return None
    return int(float(val))


def fmt_eur_court(val: int | None) -> str:
    if val is None or val <= 0:
        return "N/D"
    if val >= 1_000_000:
        return f"€{val / 1_000_000:.1f}M"
    if val >= 1_000:
        return f"€{val / 1_000:.0f}K"
    return f"€{val}"


def fmt_eur_complet(val: int | None) -> str:
    if val is None or val <= 0:
        return "N/D"
    return f"{val:,}".replace(",", " ") + " €"


STYLE_CSS = """\
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
  --ink: #202124;
  --ink-secondary: #5f6368;
  --ink-muted: #70757a;
  --bg: #ffffff;
  --surface: #f8f9fa;
  --surface-hover: #f1f3f4;
  --border: #e8eaed;
  --border-strong: #dadce0;
  --accent: #00a86b;
  --accent-dark: #007d50;
  --accent-soft: #e6f7f0;
  --sky: #20beff;
  --amber: #b06000;
  --amber-soft: #fef7e0;
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 16px;
  --radius-pill: 9999px;
  --shadow-sm: 0 1px 2px rgba(60, 64, 67, 0.08);
  --shadow-md: 0 4px 16px rgba(60, 64, 67, 0.10);
  --shadow-lg: 0 16px 40px rgba(32, 33, 36, 0.18);
}

* { box-sizing: border-box; }

body {
  margin: 0;
  font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  background: var(--bg);
  color: var(--ink);
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
}

header {
  position: sticky;
  top: 0;
  z-index: 40;
  background: rgba(255, 255, 255, 0.94);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--border);
  padding: 0 32px;
  min-height: 64px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-size: 1.15rem;
  font-weight: 800;
  letter-spacing: -0.025em;
  color: var(--ink);
  text-decoration: none;
}

.brand-mark {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  border-radius: 10px;
  background: var(--accent);
  color: #ffffff;
  font-size: 0.86rem;
  font-weight: 800;
}

.brand small { display: none; }

nav { display: flex; align-items: center; gap: 4px; flex-wrap: wrap; }

nav a {
  color: var(--ink-secondary);
  text-decoration: none;
  padding: 7px 14px;
  border-radius: var(--radius-pill);
  font-weight: 500;
  font-size: 0.88rem;
  transition: background 0.15s ease, color 0.15s ease;
}

nav a:hover { background: var(--surface-hover); color: var(--ink); }
nav a.actif { background: var(--ink); color: #ffffff; font-weight: 600; }

main { max-width: 1180px; margin: 0 auto; padding: 32px 24px 64px; }

h1 {
  font-size: 2rem;
  font-weight: 800;
  letter-spacing: -0.03em;
  color: var(--ink);
  margin: 0 0 8px;
  line-height: 1.2;
}

h2 {
  font-size: 1.25rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--ink);
  margin: 28px 0 14px;
}

h3 { font-size: 1.05rem; font-weight: 700; color: var(--ink); margin: 0 0 8px; }

.sous-titre { color: var(--ink-secondary); font-size: 0.96rem; margin: 0 0 22px; max-width: 780px; }

.breadcrumb {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.85rem;
  color: var(--ink-secondary);
  margin-bottom: 16px;
}
.breadcrumb a { color: var(--ink-secondary); text-decoration: none; font-weight: 500; }
.breadcrumb a:hover { color: var(--ink); text-decoration: underline; }

.hero {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 24px;
  flex-wrap: wrap;
  padding-bottom: 24px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 26px;
}

.hero-pills { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }

.meta-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 12px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--ink-secondary);
  font-size: 0.8rem;
  font-weight: 500;
}

.meta-pill.accent {
  background: var(--accent-soft);
  border-color: #b7ebd4;
  color: var(--accent-dark);
  font-weight: 600;
}

.hero-actions { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }

.kpi-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 16px;
  margin: 0 0 28px;
}

.kpi-card {
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 18px 20px;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.kpi-card:hover { border-color: var(--border-strong); box-shadow: var(--shadow-sm); }
.kpi-label { font-size: 0.78rem; font-weight: 600; color: var(--ink-secondary); text-transform: uppercase; letter-spacing: 0.04em; }
.kpi-val { font-size: 1.65rem; font-weight: 800; letter-spacing: -0.025em; color: var(--ink); margin-top: 6px; font-variant-numeric: tabular-nums; }
.kpi-sub { font-size: 0.82rem; color: var(--ink-muted); margin-top: 4px; }

.cards-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
  margin: 0 0 32px;
}

.panel {
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 22px 24px;
}

.dataset-card {
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 22px 24px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
  transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
}

.dataset-card:hover { transform: translateY(-2px); box-shadow: var(--shadow-md); border-color: var(--border-strong); }

.card-kicker {
  display: inline-block;
  font-size: 0.74rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--accent-dark);
  background: var(--accent-soft);
  padding: 3px 10px;
  border-radius: var(--radius-pill);
  margin-bottom: 10px;
}

.dataset-card h2 { font-size: 1.12rem; margin: 0 0 6px; }
.dataset-card p { margin: 0; color: var(--ink-secondary); font-size: 0.9rem; }

.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 12px;
  border-top: 1px solid var(--border);
  font-size: 0.82rem;
  color: var(--ink-muted);
}

.table-wrap {
  width: 100%;
  overflow-x: auto;
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  background: var(--bg);
}

table { width: 100%; border-collapse: collapse; background: var(--bg); font-size: 0.9rem; }

thead th {
  background: var(--surface);
  color: var(--ink-secondary);
  text-align: left;
  padding: 12px 16px;
  font-weight: 600;
  font-size: 0.78rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  border-bottom: 1px solid var(--border);
  white-space: nowrap;
}

tbody td, tfoot td { padding: 12px 16px; border-bottom: 1px solid var(--border); vertical-align: middle; }
tbody tr:last-child td { border-bottom: none; }
tbody tr { transition: background 0.12s ease; }
tbody tr:hover { background: var(--surface); }

.num { text-align: right; font-variant-numeric: tabular-nums; }
.lien-joueur { font-weight: 600; color: var(--ink); text-decoration: none; }
.lien-joueur:hover { color: var(--accent-dark); text-decoration: underline; }
.postes, .ligue { display: block; font-size: 0.78rem; color: var(--ink-muted); margin-top: 2px; }

.note-ovr {
  display: inline-block;
  font-style: normal;
  font-weight: 700;
  background: var(--accent);
  color: #ffffff;
  padding: 2px 9px;
  border-radius: var(--radius-pill);
  min-width: 36px;
  text-align: center;
}

.badge-pot {
  display: inline-block;
  margin-left: 6px;
  font-size: 0.73rem;
  padding: 2px 8px;
  border-radius: var(--radius-pill);
  background: var(--surface-hover);
  color: var(--ink-secondary);
  font-weight: 600;
}

.badge-pepite {
  display: inline-block;
  margin-left: 6px;
  font-size: 0.72rem;
  padding: 2px 8px;
  border-radius: var(--radius-pill);
  background: var(--amber-soft);
  color: var(--amber);
  font-weight: 700;
}

.pagination { margin-top: 22px; display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }
.page-courante { font-size: 0.88rem; font-weight: 600; color: var(--ink-secondary); padding: 0 8px; }

.pagination a, button, .btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  background: var(--ink);
  color: #ffffff;
  border: 1px solid var(--ink);
  padding: 8px 18px;
  border-radius: var(--radius-pill);
  text-decoration: none;
  cursor: pointer;
  font-family: inherit;
  font-size: 0.88rem;
  font-weight: 600;
  transition: background 0.15s ease, border-color 0.15s ease;
}

.pagination a:hover, button:hover, .btn:hover { background: #3c4043; border-color: #3c4043; }
.btn-secondaire { background: var(--bg); color: var(--ink); border: 1px solid var(--border-strong); }
.btn-secondaire:hover { background: var(--surface-hover); border-color: var(--ink-muted); color: var(--ink); }
button:disabled { background: var(--surface-hover); border-color: var(--border); color: var(--ink-muted); cursor: not-allowed; }

.barre-filtres {
  display: flex;
  gap: 14px;
  flex-wrap: wrap;
  align-items: flex-end;
  background: var(--surface);
  padding: 16px 18px;
  border-radius: var(--radius-lg);
  margin: 0 0 18px;
  border: 1px solid var(--border);
}

.champ { display: flex; flex-direction: column; gap: 5px; min-width: 170px; flex: 1 1 170px; }
.champ label { font-size: 0.76rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: var(--ink-secondary); }
.champ input, .champ select {
  padding: 9px 14px;
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-pill);
  background: var(--bg);
  color: var(--ink);
  font-family: inherit;
  font-size: 0.9rem;
  outline: none;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}
.champ input:focus, .champ select:focus { border-color: var(--accent-dark); box-shadow: 0 0 0 3px var(--accent-soft); }

.tabs { display: flex; gap: 6px; margin: 22px 0 18px; border-bottom: 1px solid var(--border); flex-wrap: wrap; }
.tab-btn {
  background: transparent;
  color: var(--ink-secondary);
  border: none;
  border-bottom: 2px solid transparent;
  border-radius: 0;
  padding: 10px 16px;
  margin-bottom: -1px;
  font-weight: 600;
}
.tab-btn:hover { background: var(--surface); color: var(--ink); border-color: transparent; }
.tab-btn[aria-selected="true"] { background: transparent; color: var(--ink); border-bottom: 2px solid var(--ink); }

.specs-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 20px; margin-top: 8px; }
.specs-card { background: var(--bg); border: 1px solid var(--border); border-radius: var(--radius-lg); overflow: hidden; }
.specs-card h2 { font-size: 0.98rem; margin: 0; padding: 14px 18px; background: var(--surface); border-bottom: 1px solid var(--border); }
.specs-card table th { background: transparent; color: var(--ink-secondary); text-transform: none; letter-spacing: 0; font-weight: 500; font-size: 0.88rem; padding: 10px 16px; }
.specs-card table td { font-weight: 600; padding: 10px 16px; }

.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(32, 33, 36, 0.45);
  backdrop-filter: blur(4px);
  display: none;
  align-items: center;
  justify-content: center;
  padding: 20px;
  z-index: 100;
}
.modal-backdrop.ouverte { display: flex; }
.modal-box {
  background: var(--bg);
  max-width: 560px;
  width: 100%;
  border-radius: 20px;
  padding: 26px 28px;
  box-shadow: var(--shadow-lg);
  border: 1px solid var(--border);
}

.indice-recrutement {
  display: inline-block;
  background: var(--accent-soft);
  color: var(--accent-dark);
  padding: 3px 12px;
  border-radius: var(--radius-pill);
  font-weight: 800;
}

ul.traits { display: flex; flex-wrap: wrap; gap: 8px; list-style: none; padding: 16px 18px; margin: 0; }
ul.traits li { background: var(--accent-soft); color: var(--accent-dark); padding: 4px 12px; border-radius: var(--radius-pill); font-size: 0.82rem; font-weight: 600; }

code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.85em;
  background: var(--surface-hover);
  padding: 2px 6px;
  border-radius: 6px;
  color: var(--ink);
}

footer {
  max-width: 1180px;
  margin: 0 auto 32px;
  padding: 20px 24px 0;
  border-top: 1px solid var(--border);
  font-size: 0.84rem;
  color: var(--ink-muted);
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 10px;
}
footer a { color: var(--ink-secondary); text-decoration: none; font-weight: 500; }
footer a:hover { color: var(--ink); text-decoration: underline; }
"""


SCOUT_JS = """\
(() => {
  const tbody = document.getElementById("table-scout");
  const compteur = document.getElementById("compteur-joueurs");
  const selLigue = document.getElementById("filtre-ligue");
  const selPoste = document.getElementById("filtre-poste");
  const champAge = document.getElementById("age-max");
  const champRecherche = document.getElementById("recherche-joueur");
  const btnPlus = document.getElementById("btn-charger-plus");
  const modal = document.getElementById("modal-scout");
  const modalContenu = document.getElementById("modal-scout-contenu");
  const btnFermer = document.getElementById("btn-fermer-scout");

  let joueurs = [];
  let limite = 20;

  function fmtVal(v) {
    if (!v || v <= 0) return "N/D";
    if (v >= 1000000) return "€" + (v / 1000000).toFixed(1) + "M";
    return "€" + Math.round(v / 1000) + "K";
  }

  function indiceRecrutement(j) {
    const marge = j.potential - j.overall;
    const bonusAge = Math.max(0, 28 - j.age) * 1.2;
    return Number((j.overall * 0.65 + j.potential * 0.35 + marge * 0.8 + bonusAge * 0.25).toFixed(1));
  }

  function ouvrirModal(j) {
    const indice = indiceRecrutement(j);
    modalContenu.innerHTML = `
      <h2 id="modal-scout-titre">${j.short_name} (${j.overall})</h2>
      <p class="sous-titre">${j.long_name} · ${j.club_name} (${j.league_name})</p>
      <p><strong>Indice recrutement (calcul client) :</strong> <span class="indice-recrutement">${indice.toFixed(1)}</span></p>
      <table>
        <tbody>
          <tr><td>Postes</td><td class="num">${j.player_positions}</td></tr>
          <tr><td>Âge / Potentiel</td><td class="num">${j.age} ans · Pot. ${j.potential}</td></tr>
          <tr><td>Valeur marchande</td><td class="num">${fmtVal(j.value_eur)}</td></tr>
          <tr><td>Vitesse / Tir / Passe</td><td class="num">${j.pace ?? "N/D"} / ${j.shooting ?? "N/D"} / ${j.passing ?? "N/D"}</td></tr>
          <tr><td>Dribble / Défense / Physique</td><td class="num">${j.dribbling ?? "N/D"} / ${j.defending ?? "N/D"} / ${j.physic ?? "N/D"}</td></tr>
        </tbody>
      </table>
      <p style="margin-top:14px;"><a class="btn" href="/joueur/detail.html?id=${j.player_id}">Ouvrir la fiche complète</a></p>
    `;
    modal.classList.add("ouverte");
  }

  btnFermer.addEventListener("click", () => modal.classList.remove("ouverte"));
  modal.addEventListener("click", (e) => {
    if (e.target === modal) modal.classList.remove("ouverte");
  });

  function afficher() {
    const ligue = selLigue.value;
    const poste = selPoste.value;
    const ageMax = champAge.value ? Number(champAge.value) : null;
    const q = champRecherche.value.trim().toLowerCase();

    const filtres = joueurs.filter((j) => {
      if (ligue !== "Toutes" && j.league_name !== ligue) return false;
      if (poste !== "Tous" && !j.player_positions.split(",").map((s) => s.trim()).includes(poste)) return false;
      if (ageMax !== null && j.age > ageMax) return false;
      if (q && !j.short_name.toLowerCase().includes(q) && !j.club_name.toLowerCase().includes(q) && !j.nationality_name.toLowerCase().includes(q)) return false;
      return true;
    });

    const visibles = filtres.slice(0, limite);
    compteur.textContent = `${visibles.length} joueur(s) affiché(s) sur ${filtres.length}`;

    if (visibles.length === 0) {
      tbody.innerHTML = '<tr><td colspan="7">Aucun joueur ne correspond aux critères.</td></tr>';
    } else {
      tbody.innerHTML = visibles.map((j, i) => `
        <tr class="ligne-scout" data-id="${j.player_id}" data-ligue="${j.league_name}" data-club="${j.club_name}">
          <td>${i + 1}</td>
          <td><a class="lien-joueur" href="/joueur/detail.html?id=${j.player_id}"><strong>${j.short_name}</strong></a><span class="postes">${j.player_positions}</span></td>
          <td>${j.club_name}<span class="ligue">${j.league_name}</span></td>
          <td class="num">${j.age}</td>
          <td class="num"><em class="note-ovr">${j.overall}</em><span class="badge-pot">Pot. ${j.potential}</span></td>
          <td class="num">${fmtVal(j.value_eur)}</td>
          <td><button type="button" class="btn-secondaire btn-fiche" data-id="${j.player_id}">Scout</button></td>
        </tr>
      `).join("");

      tbody.querySelectorAll(".btn-fiche").forEach((btn) => {
        btn.addEventListener("click", () => {
          const joueur = joueurs.find((x) => String(x.player_id) === btn.dataset.id);
          if (joueur) ouvrirModal(joueur);
        });
      });
    }

    if (visibles.length >= filtres.length) {
      btnPlus.disabled = true;
      btnPlus.textContent = "Tous les joueurs sont affichés";
    } else {
      btnPlus.disabled = false;
      btnPlus.textContent = "Charger 20 joueurs supplémentaires";
    }
  }

  btnPlus.addEventListener("click", () => {
    limite += 20;
    afficher();
  });
  [selLigue, selPoste].forEach((el) => el.addEventListener("change", () => { limite = 20; afficher(); }));
  [champAge, champRecherche].forEach((el) => el.addEventListener("input", () => { limite = 20; afficher(); }));

  setTimeout(() => {
    fetch("/api/top500.json")
      .then((r) => r.json())
      .then((payload) => {
        joueurs = payload.players;
        afficher();
      })
      .catch(() => {
        tbody.innerHTML = '<tr><td colspan="7">Erreur de chargement des joueurs.</td></tr>';
      });
  }, 250);
})();
"""


DUEL_JS = """\
(() => {
  const selA = document.getElementById("joueur-a");
  const selB = document.getElementById("joueur-b");
  const btnDuel = document.getElementById("btn-duel");
  const zoneDuel = document.getElementById("zone-duel");
  const tabs = document.querySelectorAll(".tab-btn");
  const btnPepites = document.getElementById("btn-pepites");
  const zonePepites = document.getElementById("zone-pepites");

  let joueurs = [];
  let onglet = "profil";
  let actif = false;

  const GROUPES = {
    profil: [
      ["overall", "Note globale (OVR)"],
      ["potential", "Potentiel (POT)"],
      ["age", "Âge (ans)"],
      ["height_cm", "Taille (cm)"],
      ["value_eur", "Valeur (€)"],
    ],
    terrain: [
      ["pace", "Vitesse (PAC)"],
      ["shooting", "Tir (SHO)"],
      ["passing", "Passe (PAS)"],
      ["dribbling", "Dribble (DRI)"],
      ["defending", "Défense (DEF)"],
      ["physic", "Physique (PHY)"],
    ],
  };

  function afficherDuel() {
    if (!actif) return;
    const a = joueurs.find((x) => String(x.player_id) === selA.value);
    const b = joueurs.find((x) => String(x.player_id) === selB.value);
    if (!a || !b) return;

    const lignes = GROUPES[onglet].map(([cle, libelle]) => {
      const va = a[cle];
      const vb = b[cle];
      const ecart = (va != null && vb != null) ? (va - vb) : null;
      const ecartTxt = ecart === null ? "N/D" : (ecart > 0 ? `+${ecart}` : `${ecart}`);
      return `
        <tr class="ligne-duel" data-stat="${cle}">
          <td>${libelle}</td>
          <td class="num val-a">${va ?? "N/D"}</td>
          <td class="num val-b">${vb ?? "N/D"}</td>
          <td class="num val-ecart">${ecartTxt}</td>
        </tr>
      `;
    }).join("");

    zoneDuel.innerHTML = `
      <h3>${a.short_name} vs ${b.short_name}</h3>
      <table id="tableau-duel">
        <thead><tr><th>Critère</th><th class="num">${a.short_name}</th><th class="num">${b.short_name}</th><th class="num">Écart (A - B)</th></tr></thead>
        <tbody>${lignes}</tbody>
      </table>
    `;
  }

  tabs.forEach((btn) => {
    btn.addEventListener("click", () => {
      onglet = btn.dataset.tab;
      tabs.forEach((t) => t.setAttribute("aria-selected", String(t === btn)));
      afficherDuel();
    });
  });

  btnDuel.addEventListener("click", () => {
    actif = true;
    afficherDuel();
  });

  btnPepites.addEventListener("click", () => {
    const u21 = joueurs
      .filter((j) => j.age <= 21)
      .map((j) => ({
        id: j.player_id,
        nom: j.short_name,
        club: j.club_name,
        age: j.age,
        ovr: j.overall,
        pot: j.potential,
        marge: j.potential - j.overall,
        score_pepite: Number((j.potential * 0.7 + (j.potential - j.overall) * 2.5 - j.age * 0.5).toFixed(2)),
      }))
      .sort((x, y) => y.score_pepite - x.score_pepite || y.pot - x.pot || x.nom.localeCompare(y.nom))
      .slice(0, 10);

    zonePepites.innerHTML = `
      <table id="table-pepites">
        <thead><tr><th>Rang</th><th>Joueur</th><th>Club</th><th class="num">Âge</th><th class="num">OVR → POT</th><th class="num">Score pépite</th></tr></thead>
        <tbody>
          ${u21.map((p, idx) => `
            <tr class="ligne-pepite" data-id="${p.id}">
              <td>${idx + 1}</td>
              <td>${p.nom}</td>
              <td>${p.club}</td>
              <td class="num">${p.age}</td>
              <td class="num">${p.ovr} → ${p.pot} (+${p.marge})</td>
              <td class="num col-score">${p.score_pepite.toFixed(2)}</td>
            </tr>
          `).join("")}
        </tbody>
      </table>
    `;
  });

  fetch("/api/top500.json")
    .then((r) => r.json())
    .then((payload) => {
      joueurs = payload.players;
      const opts = joueurs.map((j) => `<option value="${j.player_id}">${j.short_name} (${j.overall} · ${j.club_name})</option>`).join("");
      selA.innerHTML = opts;
      selB.innerHTML = opts;
      selA.value = "231747"; // K. Mbappé
      selB.value = "277643"; // Lamine Yamal
    });
})();
"""


JOUEUR_DETAIL_JS = """\
(() => {
  const conteneur = document.getElementById("fiche-joueur-conteneur");
  const filJoueur = document.getElementById("fil-joueur");
  const params = new URLSearchParams(window.location.search);
  const idParam = (params.get("id") || "").trim();

  function fmtCourt(v) {
    if (!v || v <= 0) return "N/D";
    if (v >= 1000000) return "€" + (v / 1000000).toFixed(1) + "M";
    if (v >= 1000) return "€" + Math.round(v / 1000) + "K";
    return "€" + v;
  }

  function fmtComplet(v) {
    if (!v || v <= 0) return "N/D";
    return String(v).replace(/\\B(?=(\\d{3})+(?!\\d))/g, " ") + " €";
  }

  fetch("/api/top500.json")
    .then((r) => r.json())
    .then((payload) => {
      const j = idParam
        ? payload.players.find((x) => String(x.player_id) === idParam)
        : payload.players[0];

      if (!j) {
        conteneur.innerHTML = `<div class="panel"><h1>Joueur introuvable</h1><p>Aucun joueur ne correspond au paramètre <code>id=${idParam}</code>.</p><p><a class="btn" href="/joueurs/page-1.html">Retour au classement</a></p></div>`;
        return;
      }

      document.title = `${j.short_name} | FC26 Scouting`;
      if (filJoueur) filJoueur.textContent = j.short_name;

      const traitsHtml = j.player_traits && j.player_traits.length > 0
        ? `<section class="specs-card" style="margin-top:20px;"><h2>Styles de jeu</h2><ul class="traits">${j.player_traits.map((t) => `<li>${t}</li>`).join("")}</ul></section>`
        : "";

      conteneur.innerHTML = `
        <article class="fiche-joueur" data-id="${j.player_id}" data-club="${j.club_name}" data-ligue="${j.league_name}">
          <section class="hero">
            <div>
              <h1>${j.short_name} <em class="note-ovr">${j.overall}</em> <span class="badge-pot">Pot. ${j.potential}</span></h1>
              <p class="sous-titre" style="margin-bottom:0;">${j.long_name}</p>
              <div class="hero-pills">
                <span class="meta-pill accent">${j.club_name}</span>
                <span class="meta-pill">${j.league_name}</span>
                <span class="meta-pill">${j.nationality_name}</span>
                <span class="meta-pill">${j.player_positions}</span>
              </div>
            </div>
            <div class="hero-actions">
              <a class="btn btn-secondaire" href="/joueurs/page-1.html">← Retour au classement</a>
            </div>
          </section>

          <section class="kpi-grid">
            <div class="kpi-card"><div class="kpi-label">Note / Potentiel</div><div class="kpi-val">${j.overall} / ${j.potential}</div><div class="kpi-sub">Rang #${j.rank} mondial</div></div>
            <div class="kpi-card"><div class="kpi-label">Valeur marchande</div><div class="kpi-val">${fmtCourt(j.value_eur)}</div><div class="kpi-sub">Salaire : ${fmtCourt(j.wage_eur)}/sem.</div></div>
            <div class="kpi-card"><div class="kpi-label">Âge &amp; gabarit</div><div class="kpi-val">${j.age} ans</div><div class="kpi-sub">${j.height_cm ?? "N/D"} cm · ${j.weight_kg ?? "N/D"} kg</div></div>
            <div class="kpi-card"><div class="kpi-label">Clause libératoire</div><div class="kpi-val">${fmtCourt(j.release_clause_eur)}</div><div class="kpi-sub">Pied fort : ${j.preferred_foot}</div></div>
          </section>

          <div class="specs-grid">
            <section class="specs-card">
              <h2>Profil et données contractuelles</h2>
              <table>
                <tbody>
                  <tr><th>Postes</th><td class="num" data-champ="postes">${j.player_positions}</td></tr>
                  <tr><th>Âge</th><td class="num" data-champ="age">${j.age} ans</td></tr>
                  <tr><th>Taille / Poids</th><td class="num" data-champ="physique">${j.height_cm ?? "N/D"} cm · ${j.weight_kg ?? "N/D"} kg</td></tr>
                  <tr><th>Pied fort / Mauvais pied / Gestes</th><td class="num" data-champ="pied">${j.preferred_foot} · ${j.weak_foot}★ · ${j.skill_moves}★</td></tr>
                  <tr><th>Valeur marchande</th><td class="num" data-champ="valeur">${fmtComplet(j.value_eur)}</td></tr>
                  <tr><th>Salaire hebdomadaire</th><td class="num" data-champ="salaire">${fmtComplet(j.wage_eur)}</td></tr>
                  <tr><th>Clause libératoire</th><td class="num" data-champ="clause">${fmtComplet(j.release_clause_eur)}</td></tr>
                </tbody>
              </table>
            </section>

            <section class="specs-card">
              <h2>Attributs terrain</h2>
              <table>
                <tbody>
                  <tr><th>Vitesse (PAC)</th><td class="num" data-stat="pace">${j.pace ?? "N/D"}</td></tr>
                  <tr><th>Tir (SHO)</th><td class="num" data-stat="shooting">${j.shooting ?? "N/D"}</td></tr>
                  <tr><th>Passe (PAS)</th><td class="num" data-stat="passing">${j.passing ?? "N/D"}</td></tr>
                  <tr><th>Dribble (DRI)</th><td class="num" data-stat="dribbling">${j.dribbling ?? "N/D"}</td></tr>
                  <tr><th>Défense (DEF)</th><td class="num" data-stat="defending">${j.defending ?? "N/D"}</td></tr>
                  <tr><th>Physique (PHY)</th><td class="num" data-stat="physic">${j.physic ?? "N/D"}</td></tr>
                </tbody>
              </table>
            </section>
          </div>
          ${traitsHtml}
        </article>
      `;
    })
    .catch(() => {
      conteneur.innerHTML = '<div class="panel"><p>Erreur de chargement de la fiche joueur.</p></div>';
    });
})();
"""


def layout_html(titre: str, corps: str, actif: str = "", extra_js: str = "") -> str:
    def cls(nom: str) -> str:
        return ' class="actif"' if actif == nom else ""

    return f"""\
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(titre)} | FC26 Scouting</title>
  <link rel="stylesheet" href="/assets/style.css">
</head>
<body>
  <header>
    <a class="brand" href="/"><span class="brand-mark">FC</span>FC26 Scouting<small>Base de joueurs FC 26 (Top 500 Kaggle)</small></a>
    <nav>
      <a href="/"{cls("accueil")}>Accueil</a>
      <a href="/joueurs/page-1.html"{cls("joueurs")}>Classement</a>
      <a href="/scout.html"{cls("scout")}>Centre Scout</a>
      <a href="/duel.html"{cls("duel")}>Comparateur</a>
      <a href="/api/top500.json">JSON</a>
    </nav>
  </header>
  <main>
{corps}
  </main>
  <footer>
    <span>FC26 Scouting — Données Kaggle <code>FC26_20250921.csv</code> (Top 500 joueurs)</span>
    <span><a href="/robots.txt">robots.txt</a> · <a href="/sitemap.xml">sitemap.xml</a> · <a href="/api/leagues.json">leagues.json</a></span>
  </footer>
  {extra_js}
</body>
</html>
"""


def extraire_top500_depuis_zip(zip_path: Path) -> list[dict]:
    with zipfile.ZipFile(zip_path) as zf:
        csv_name = [n for n in zf.namelist() if n.endswith(".csv")][0]
        with zf.open(csv_name) as raw:
            rows = list(csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig")))

    rows.sort(
        key=lambda r: (
            -int(r.get("overall") or 0),
            -int(r.get("potential") or 0),
            int(r.get("player_id") or 0),
        )
    )
    top500 = rows[:500]
    CSV_COMPACT.parent.mkdir(parents=True, exist_ok=True)
    with CSV_COMPACT.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=KEEP_COLS)
        writer.writeheader()
        for r in top500:
            writer.writerow({k: r.get(k, "") for k in KEEP_COLS})
    return top500


def charger_top500(kaggle_zip: Path | None) -> list[dict]:
    if kaggle_zip is not None and kaggle_zip.exists():
        extraire_top500_depuis_zip(kaggle_zip)
    if not CSV_COMPACT.exists():
        raise SystemExit(f"Source introuvable : {CSV_COMPACT}. Passez --kaggle-zip.")

    joueurs = []
    with CSV_COMPACT.open(encoding="utf-8", newline="") as f:
        for idx, r in enumerate(csv.DictReader(f), start=1):
            joueurs.append({
                "rank": idx,
                "player_id": int(r["player_id"]),
                "short_name": r["short_name"].strip(),
                "long_name": r["long_name"].strip(),
                "player_positions": r["player_positions"].strip(),
                "overall": int(r["overall"]),
                "potential": int(r["potential"]),
                "value_eur": to_int(r["value_eur"]),
                "wage_eur": to_int(r["wage_eur"]),
                "release_clause_eur": to_int(r["release_clause_eur"]),
                "age": int(r["age"]),
                "height_cm": to_int(r["height_cm"]),
                "weight_kg": to_int(r["weight_kg"]),
                "league_name": r["league_name"].strip() or "Autre",
                "club_name": r["club_name"].strip() or "Libre",
                "nationality_name": r["nationality_name"].strip(),
                "preferred_foot": r["preferred_foot"].strip(),
                "weak_foot": to_int(r["weak_foot"]),
                "skill_moves": to_int(r["skill_moves"]),
                "pace": to_int(r["pace"]),
                "shooting": to_int(r["shooting"]),
                "passing": to_int(r["passing"]),
                "dribbling": to_int(r["dribbling"]),
                "defending": to_int(r["defending"]),
                "physic": to_int(r["physic"]),
                "player_traits": [t.strip() for t in r["player_traits"].split(",") if t.strip()],
            })
    return joueurs


def generer(kaggle_zip: Path | None) -> None:
    joueurs = charger_top500(kaggle_zip)
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    (OUT_DIR / "assets").mkdir(parents=True)
    (OUT_DIR / "api").mkdir(parents=True)
    (OUT_DIR / "joueurs").mkdir(parents=True)
    (OUT_DIR / "joueur").mkdir(parents=True)

    (OUT_DIR / "assets" / "style.css").write_text(STYLE_CSS, encoding="utf-8", newline="\n")
    (OUT_DIR / "assets" / "scout.js").write_text(SCOUT_JS, encoding="utf-8", newline="\n")
    (OUT_DIR / "assets" / "duel.js").write_text(DUEL_JS, encoding="utf-8", newline="\n")
    (OUT_DIR / "assets" / "joueur-detail.js").write_text(JOUEUR_DETAIL_JS, encoding="utf-8", newline="\n")

    (OUT_DIR / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nAllow: /joueurs/\nAllow: /joueur/\nAllow: /api/\nDisallow: /admin/\nSitemap: https://fc26players.netlify.app/sitemap.xml\n",
        encoding="utf-8",
        newline="\n",
    )
    (OUT_DIR / "_headers").write_text(
        "/api/*\n  Content-Type: application/json; charset=utf-8\n  Access-Control-Allow-Origin: *\n",
        encoding="utf-8",
        newline="\n",
    )
    (OUT_DIR / "404.html").write_text(
        layout_html("Page introuvable", '<h1>404 — Joueur ou page introuvable</h1><p><a class="btn" href="/">Retour à l\'accueil</a></p>'),
        encoding="utf-8",
        newline="\n",
    )

    # Stats par ligue (Top 500)
    ligues_map: dict[str, list[dict]] = {}
    for j in joueurs:
        ligues_map.setdefault(j["league_name"], []).append(j)
    ligues_stats = []
    for ligue, grp in sorted(ligues_map.items(), key=lambda x: (-len(x[1]), x[0])):
        vals = [x["value_eur"] for x in grp if x["value_eur"]]
        ligues_stats.append({
            "league_name": ligue,
            "nb_joueurs": len(grp),
            "note_moyenne": round(sum(x["overall"] for x in grp) / len(grp), 2),
            "age_moyen": round(sum(x["age"] for x in grp) / len(grp), 1),
            "valeur_moyenne_eur": round(sum(vals) / len(vals)) if vals else 0,
        })

    # JSON APIs
    (OUT_DIR / "api" / "top500.json").write_text(
        json.dumps({"dataset": "FC26_20250921.csv", "count": len(joueurs), "players": joueurs}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    (OUT_DIR / "api" / "leagues.json").write_text(
        json.dumps({"count": len(ligues_stats), "leagues": ligues_stats}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    # Accueil
    val_max = max(j["value_eur"] or 0 for j in joueurs)
    lignes_ligues = "\n".join(
        f"""\
        <tr class="ligne-ligue" data-ligue="{escape(l['league_name'])}">
          <td>{escape(l['league_name'])}</td>
          <td class="num">{l['nb_joueurs']}</td>
          <td class="num">{l['note_moyenne']:.2f}</td>
          <td class="num">{l['age_moyen']:.1f} ans</td>
          <td class="num">{fmt_eur_court(l['valeur_moyenne_eur'])}</td>
        </tr>"""
        for l in ligues_stats[:10]
    )

    corps_accueil = f"""\
    <section class="hero">
      <div>
        <h1>Base de joueurs FC 26</h1>
        <p class="sous-titre">Portail construit à partir du dataset Kaggle <code>FC26_20250921.csv</code> : classement HTML statique, fiches détaillées, API JSON et outils interactifs JavaScript.</p>
        <div class="hero-pills">
          <span class="meta-pill accent">500 joueurs</span>
          <span class="meta-pill">10 pages HTML · fiche dynamique JS</span>
          <span class="meta-pill">{len(ligues_stats)} ligues</span>
          <span class="meta-pill">HTML · JSON · JS</span>
        </div>
      </div>
      <div class="hero-actions">
        <a class="btn" href="/joueurs/page-1.html">Ouvrir le classement</a>
        <a class="btn btn-secondaire" href="/api/top500.json">Télécharger JSON</a>
      </div>
    </section>

    <section class="kpi-grid">
      <div class="kpi-card"><div class="kpi-label">Joueurs suivis</div><div class="kpi-val">{len(joueurs)}</div><div class="kpi-sub">10 pages HTML · 500 joueurs complets</div></div>
      <div class="kpi-card"><div class="kpi-label">Meilleure note</div><div class="kpi-val">{joueurs[0]['overall']}</div><div class="kpi-sub">{escape(joueurs[0]['short_name'])} &amp; {escape(joueurs[1]['short_name'])}</div></div>
      <div class="kpi-card"><div class="kpi-label">Valeur maximale</div><div class="kpi-val">{fmt_eur_court(val_max)}</div><div class="kpi-sub">Marché des transferts FC 26</div></div>
      <div class="kpi-card"><div class="kpi-label">Championnats</div><div class="kpi-val">{len(ligues_stats)}</div><div class="kpi-sub">Ligues représentées</div></div>
    </section>

    <section class="cards-grid">
      <div class="dataset-card">
        <div>
          <span class="card-kicker">HTML statique</span>
          <h2>Classement paginé (500 joueurs)</h2>
          <p>10 pages HTML (50 joueurs par page) avec badges de potentiel, pépites optionnelles et fiche dynamique <code>/joueur/detail.html?id=...</code>.</p>
        </div>
        <div class="card-footer">
          <span>/joueurs/page-1.html</span>
          <a class="btn btn-secondaire" href="/joueurs/page-1.html">Ouvrir</a>
        </div>
      </div>
      <div class="dataset-card">
        <div>
          <span class="card-kicker">JavaScript · DOM</span>
          <h2>Centre Scout interactif</h2>
          <p>500 joueurs chargés côté client, filtres ligue / poste / âge, bouton « Charger plus » et modale calculée.</p>
        </div>
        <div class="card-footer">
          <span>/scout.html</span>
          <a class="btn btn-secondaire" href="/scout.html">Ouvrir</a>
        </div>
      </div>
      <div class="dataset-card">
        <div>
          <span class="card-kicker">JavaScript · Calcul client</span>
          <h2>Duel &amp; Top 10 Pépites U21</h2>
          <p>Comparateur 1 contre 1 par onglets et classement U21 calculé uniquement dans le navigateur.</p>
        </div>
        <div class="card-footer">
          <span>/duel.html</span>
          <a class="btn btn-secondaire" href="/duel.html">Ouvrir</a>
        </div>
      </div>
    </section>

    <h2>Top 10 des championnats (sur le Top 500)</h2>
    <div class="table-wrap">
      <table id="table-ligues">
        <thead>
          <tr><th>Ligue</th><th class="num">Joueurs</th><th class="num">Note moy.</th><th class="num">Âge moy.</th><th class="num">Valeur moy.</th></tr>
        </thead>
        <tbody>
{lignes_ligues}
        </tbody>
      </table>
    </div>"""
    (OUT_DIR / "index.html").write_text(layout_html("Accueil", corps_accueil, actif="accueil"), encoding="utf-8", newline="\n")

    # 10 pages statiques /joueurs/page-1.html .. page-10.html (500 joueurs, 50 par page)
    liste_statique = joueurs[:TOP_STATIQUE]
    nb_pages = (len(liste_statique) + PER_PAGE - 1) // PER_PAGE
    for num_page in range(1, nb_pages + 1):
        debut = (num_page - 1) * PER_PAGE
        lot = liste_statique[debut : debut + PER_PAGE]
        tr_list = []
        for j in lot:
            pepite = '<span class="badge-pepite">Pépite</span>' if (j["age"] <= 21 and j["potential"] >= 87) else ""
            tr_list.append(
                f"""\
        <tr class="ligne-joueur" data-id="{j['player_id']}" data-club="{escape(j['club_name'])}" data-ligue="{escape(j['league_name'])}" data-nation="{escape(j['nationality_name'])}">
          <td class="num col-rang">{j['rank']}</td>
          <td><a class="lien-joueur" href="/joueur/detail.html?id={j['player_id']}">{escape(j['short_name'])}</a><small class="postes">{escape(j['player_positions'])}</small></td>
          <td><span class="club">{escape(j['club_name'])}</span><small class="ligue">{escape(j['league_name'])}</small></td>
          <td>{escape(j['nationality_name'])}</td>
          <td class="num col-age">{j['age']}</td>
          <td class="num col-note"><em class="note-ovr">{j['overall']}</em><span class="badge-pot">Pot. {j['potential']}</span>{pepite}</td>
          <td class="num col-valeur"><span class="valeur-eur">{fmt_eur_court(j['value_eur'])}</span></td>
        </tr>"""
            )

        nav_liens = []
        if num_page > 1:
            nav_liens.append(f'<a class="precedent" href="/joueurs/page-{num_page - 1}.html">Précédent</a>')
        nav_liens.append(f'<span class="page-courante">Page {num_page} / {nb_pages}</span>')
        if num_page < nb_pages:
            nav_liens.append(f'<a class="suivant" href="/joueurs/page-{num_page + 1}.html">Suivant</a>')

        corps_page = f"""\
    <div class="breadcrumb"><a href="/">Accueil</a><span>/</span><span>Classement (500 joueurs)</span></div>
    <h1>Classement FC 26 — Page {num_page} / {nb_pages}</h1>
    <p class="sous-titre">Rangs {debut + 1} à {debut + len(lot)} sur {len(liste_statique)} joueurs.</p>
    <div class="table-wrap">
      <table class="table-joueurs">
        <thead>
          <tr>
            <th class="num">#</th>
            <th>Joueur et postes</th>
            <th>Club et ligue</th>
            <th>Nationalité</th>
            <th class="num">Âge</th>
            <th class="num">Note et potentiel</th>
            <th class="num">Valeur</th>
          </tr>
        </thead>
        <tbody>
{chr(10).join(tr_list)}
        </tbody>
      </table>
    </div>
    <nav class="pagination" aria-label="Pagination des joueurs">
      {' '.join(nav_liens)}
    </nav>"""
        (OUT_DIR / "joueurs" / f"page-{num_page}.html").write_text(
            layout_html(f"Classement — Page {num_page}", corps_page, actif="joueurs"),
            encoding="utf-8",
            newline="\n",
        )

    # Fiche joueur dynamique unique /joueur/detail.html?id=<player_id>
    corps_detail = """\
    <div class="breadcrumb"><a href="/">Accueil</a><span>/</span><a href="/joueurs/page-1.html">Classement</a><span>/</span><span id="fil-joueur">Fiche joueur</span></div>
    <div id="fiche-joueur-conteneur">
      <div class="panel"><p class="sous-titre" style="margin:0;">Chargement de la fiche joueur depuis <code>/api/top500.json</code>...</p></div>
    </div>"""
    (OUT_DIR / "joueur" / "detail.html").write_text(
        layout_html("Fiche joueur", corps_detail, actif="joueurs", extra_js='<script src="/assets/joueur-detail.js"></script>'),
        encoding="utf-8",
        newline="\n",
    )

    # Page Centre Scout dynamique (JS)
    opts_ligues = "\n".join(
        f'          <option value="{escape(l["league_name"])}">{escape(l["league_name"])}</option>'
        for l in ligues_stats[:12]
    )
    postes_principaux = ["ST", "LW", "RW", "CAM", "CM", "CDM", "CB", "LB", "RB", "GK"]
    opts_postes = "\n".join(f'          <option value="{p}">{p}</option>' for p in postes_principaux)

    corps_scout = f"""\
    <h1>Centre Scout interactif (rendu JavaScript)</h1>
    <p class="sous-titre">Les 500 joueurs sont chargés côté client via <code>fetch("/api/top500.json")</code> : le HTML initial ne contient aucune ligne joueur.</p>

    <div class="barre-filtres">
      <div class="champ">
        <label for="filtre-ligue">Ligue</label>
        <select id="filtre-ligue" aria-label="Ligue">
          <option value="Toutes">Toutes</option>
{opts_ligues}
        </select>
      </div>
      <div class="champ">
        <label for="filtre-poste">Poste</label>
        <select id="filtre-poste" aria-label="Poste">
          <option value="Tous">Tous</option>
{opts_postes}
        </select>
      </div>
      <div class="champ">
        <label for="age-max">Âge maximum</label>
        <input id="age-max" type="number" min="16" max="45" aria-label="Âge maximum" placeholder="Ex. 21">
      </div>
      <div class="champ">
        <label for="recherche-joueur">Rechercher un joueur ou un club</label>
        <input id="recherche-joueur" type="search" aria-label="Rechercher un joueur ou un club" placeholder="Ex. Paris, Mbappé...">
      </div>
    </div>

    <p id="compteur-joueurs" class="sous-titre">Chargement...</p>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>#</th>
            <th>Joueur</th>
            <th>Club et ligue</th>
            <th class="num">Âge</th>
            <th class="num">Note</th>
            <th class="num">Valeur</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody id="table-scout">
          <tr class="chargement"><td colspan="7">Chargement des 500 joueurs FC 26...</td></tr>
        </tbody>
      </table>
    </div>

    <div class="pagination">
      <button id="btn-charger-plus" type="button">Charger 20 joueurs supplémentaires</button>
    </div>

    <div id="modal-scout" class="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="modal-scout-titre">
      <div class="modal-box">
        <div id="modal-scout-contenu"></div>
        <div style="margin-top:16px; text-align:right;">
          <button id="btn-fermer-scout" type="button" class="btn-secondaire">Fermer</button>
        </div>
      </div>
    </div>"""
    (OUT_DIR / "scout.html").write_text(
        layout_html("Centre Scout", corps_scout, actif="scout", extra_js='<script src="/assets/scout.js"></script>'),
        encoding="utf-8",
        newline="\n",
    )

    # Page Duel + Top 10 Pépites U21 (JS)
    corps_duel = """\
    <h1>Comparateur 1 contre 1 et pépites U21</h1>
    <p class="sous-titre">Comparez deux joueurs parmi les 500 de la base par onglets ou déclenchez le calcul client du Top 10 des pépites U21.</p>

    <div class="barre-filtres">
      <div class="champ">
        <label for="joueur-a">Joueur A</label>
        <select id="joueur-a" aria-label="Joueur A"></select>
      </div>
      <div class="champ">
        <label for="joueur-b">Joueur B</label>
        <select id="joueur-b" aria-label="Joueur B"></select>
      </div>
      <div>
        <button id="btn-duel" type="button">Comparer les deux joueurs</button>
      </div>
    </div>

    <div class="tabs" role="tablist" aria-label="Catégories comparées">
      <button type="button" class="tab-btn" role="tab" data-tab="profil" aria-selected="true">Profil &amp; Marché</button>
      <button type="button" class="tab-btn" role="tab" data-tab="terrain" aria-selected="false">Statistiques terrain</button>
    </div>

    <section id="zone-duel" class="panel">
      <p class="sous-titre" style="margin:0;">Sélectionnez deux joueurs puis cliquez sur « Comparer les deux joueurs ».</p>
    </section>

    <section class="panel" style="margin-top:24px;">
      <h2>Top 10 Pépites U21 (calculé uniquement côté client)</h2>
      <p>Score calculé en JavaScript dans le navigateur à partir du potentiel, de la marge de progression et de l'âge : ce classement n'existe pas dans les fichiers JSON bruts.</p>
      <p><button id="btn-pepites" type="button">Calculer le Top 10 pépites U21</button></p>
      <div id="zone-pepites"></div>
    </section>"""
    (OUT_DIR / "duel.html").write_text(
        layout_html("Comparateur FC 26", corps_duel, actif="duel", extra_js='<script src="/assets/duel.js"></script>'),
        encoding="utf-8",
        newline="\n",
    )

    # Sitemap XML & README
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(
            f"  <url><loc>https://fc26players.netlify.app/{p}</loc></url>\n"
            for p in ["", "scout.html", "duel.html", *[f"joueurs/page-{i}.html" for i in range(1, nb_pages + 1)]]
        )
        + "</urlset>\n"
    )
    (OUT_DIR / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Génère le site statique fc26-players.")
    parser.add_argument("--kaggle-zip", type=Path, default=None, help="Chemin optionnel vers le zip Kaggle FC 26")
    args = parser.parse_args()
    generer(args.kaggle_zip)
    nb = sum(1 for p in OUT_DIR.rglob("*") if p.is_file())
    print(f"Site fc26-players généré dans {OUT_DIR} ({nb} fichiers)")
