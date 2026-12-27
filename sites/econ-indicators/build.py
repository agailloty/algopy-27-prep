#!/usr/bin/env python3
"""Génère le site statique econ-indicators dans dist/ (prêt pour Netlify).

Source : data/indicators.csv (167 pays, 24 colonnes).

Usage :
    python3 build.py
"""

from __future__ import annotations

import csv
from html import escape
import json
from pathlib import Path
import re
import shutil
import statistics
import unicodedata


SITE_DIR = Path(__file__).resolve().parent
CSV_SOURCE = SITE_DIR / "data" / "indicators.csv"
OUT_DIR = SITE_DIR / "dist"
PER_PAGE = 20

NUMERIC_FIELDS = [
    "GDP_CAPITA",
    "BALANCE",
    "MANUFACTURE_IMPORTS",
    "SERVICE_EMPLOYMENT",
    "FOREIGN_INVESTMENT",
    "FUEL_EXPORTS",
    "GROSS_SAVINGS",
    "INFLATION",
    "EXPORT_TELECOM",
    "LIFE_EXPECTANCY",
    "ELECTRICITY_ACCESS",
    "FERTILITY_RATE",
    "HUMAN_CAPITAL_INDEX",
    "FEMALE_LABOR_FORCE",
    "POPULATION_65_ABOVE",
    "EDUCATION_EXPENDITURE",
    "URBAN_POPULATION",
    "CO2_EMISSIONS",
    "ARMED_FORCE",
    "SURFACE_AREA",
    "EXPORTS_GOOD_SERVICES",
]


def slugify(texte: str) -> str:
    norm = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", norm.lower()).strip("-")


def fmt_fr(val: float, dec: int = 1) -> str:
    s = f"{val:,.{dec}f}"
    return s.replace(",", " ").replace(".", ",")


def tendance_inflation(val: float) -> tuple[str, str]:
    if val >= 10.0:
        return "Critique", "critique"
    if val >= 5.0:
        return "Élevée", "elevee"
    if val >= 1.5:
        return "Modérée", "moderee"
    return "Faible", "faible"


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
  --accent: #20beff;
  --accent-dark: #008abc;
  --accent-soft: #e8f7fe;
  --green: #137333;
  --green-soft: #e6f4ea;
  --amber: #b06000;
  --amber-soft: #fef7e0;
  --red: #c5221f;
  --red-soft: #fce8e6;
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

/* Sticky Kaggle-style white navigation bar */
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
  font-size: 0.9rem;
  font-weight: 800;
}

.brand small {
  display: none;
}

nav {
  display: flex;
  align-items: center;
  gap: 4px;
  flex-wrap: wrap;
}

nav a {
  color: var(--ink-secondary);
  text-decoration: none;
  padding: 7px 14px;
  border-radius: var(--radius-pill);
  font-weight: 500;
  font-size: 0.88rem;
  transition: background 0.15s ease, color 0.15s ease;
}

nav a:hover {
  background: var(--surface-hover);
  color: var(--ink);
}

nav a.actif {
  background: var(--ink);
  color: #ffffff;
  font-weight: 600;
}

main {
  max-width: 1180px;
  margin: 0 auto;
  padding: 32px 24px 64px;
}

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

h3 {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--ink);
  margin: 0 0 8px;
}

.sous-titre {
  color: var(--ink-secondary);
  font-size: 0.96rem;
  margin: 0 0 22px;
  max-width: 780px;
}

/* Breadcrumb & dataset hero */
.breadcrumb {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.85rem;
  color: var(--ink-secondary);
  margin-bottom: 16px;
}

.breadcrumb a {
  color: var(--ink-secondary);
  text-decoration: none;
  font-weight: 500;
}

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

.hero-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 12px;
}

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
  border-color: #bce8fc;
  color: var(--accent-dark);
  font-weight: 600;
}

.hero-actions {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
  align-items: center;
}

/* KPI Strip */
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

.kpi-card:hover {
  border-color: var(--border-strong);
  box-shadow: var(--shadow-sm);
}

.kpi-label {
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--ink-secondary);
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.kpi-val {
  font-size: 1.65rem;
  font-weight: 800;
  letter-spacing: -0.025em;
  color: var(--ink);
  margin-top: 6px;
  font-variant-numeric: tabular-nums;
}

.kpi-sub {
  font-size: 0.82rem;
  color: var(--ink-muted);
  margin-top: 4px;
}

/* Kaggle-inspired cards */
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

.dataset-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
  border-color: var(--border-strong);
}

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

.dataset-card h2 {
  font-size: 1.12rem;
  margin: 0 0 6px;
}

.dataset-card p {
  margin: 0;
  color: var(--ink-secondary);
  font-size: 0.9rem;
}

.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 12px;
  border-top: 1px solid var(--border);
  font-size: 0.82rem;
  color: var(--ink-muted);
}

/* Modern Data Explorer Tables */
.table-wrap {
  width: 100%;
  overflow-x: auto;
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  background: var(--bg);
}

table {
  width: 100%;
  border-collapse: collapse;
  background: var(--bg);
  font-size: 0.9rem;
}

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

tbody td, tfoot td {
  padding: 12px 16px;
  border-bottom: 1px solid var(--border);
  vertical-align: middle;
}

tbody tr:last-child td { border-bottom: none; }
tbody tr { transition: background 0.12s ease; }
tbody tr:hover { background: var(--surface); }

tfoot td {
  background: var(--surface);
  font-weight: 700;
  border-top: 1px solid var(--border-strong);
  border-bottom: none;
}

.num { text-align: right; font-variant-numeric: tabular-nums; }

.lien-pays {
  font-weight: 600;
  color: var(--ink);
  text-decoration: none;
}

.lien-pays:hover {
  color: var(--accent-dark);
  text-decoration: underline;
}

.region-tag {
  display: block;
  font-size: 0.78rem;
  color: var(--ink-muted);
  margin-top: 2px;
}

/* Soft semantic badges */
.badge-revenu {
  display: inline-block;
  margin-left: 8px;
  font-size: 0.72rem;
  padding: 2px 9px;
  border-radius: var(--radius-pill);
  background: var(--surface-hover);
  color: var(--ink-secondary);
  font-weight: 600;
}

.tag-tendance {
  display: inline-block;
  margin-left: 8px;
  font-size: 0.72rem;
  padding: 2px 8px;
  border-radius: var(--radius-pill);
  font-weight: 600;
}
.tag-tendance.faible { background: var(--green-soft); color: var(--green); }
.tag-tendance.moderee { background: var(--accent-soft); color: var(--accent-dark); }
.tag-tendance.elevee { background: var(--amber-soft); color: var(--amber); }
.tag-tendance.critique { background: var(--red-soft); color: var(--red); }

.alerte-inflation {
  display: inline-block;
  margin-left: 6px;
  font-size: 0.7rem;
  padding: 2px 8px;
  border-radius: var(--radius-pill);
  background: var(--red);
  color: #ffffff;
  font-weight: 700;
}

/* Kaggle pill buttons */
.pagination {
  margin-top: 22px;
  display: flex;
  gap: 10px;
  align-items: center;
  flex-wrap: wrap;
}

.page-courante {
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--ink-secondary);
  padding: 0 8px;
}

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
  transition: background 0.15s ease, border-color 0.15s ease, transform 0.1s ease;
}

.pagination a:hover, button:hover, .btn:hover {
  background: #3c4043;
  border-color: #3c4043;
}

.btn-secondaire {
  background: var(--bg);
  color: var(--ink);
  border: 1px solid var(--border-strong);
}

.btn-secondaire:hover {
  background: var(--surface-hover);
  border-color: var(--ink-muted);
  color: var(--ink);
}

button:disabled {
  background: var(--surface-hover);
  border-color: var(--border);
  color: var(--ink-muted);
  cursor: not-allowed;
}

/* Filter bar */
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

.champ {
  display: flex;
  flex-direction: column;
  gap: 5px;
  min-width: 180px;
  flex: 1 1 180px;
}

.champ label {
  font-size: 0.76rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--ink-secondary);
}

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

.champ input:focus, .champ select:focus {
  border-color: var(--accent-dark);
  box-shadow: 0 0 0 3px var(--accent-soft);
}

/* Kaggle underline tabs */
.tabs {
  display: flex;
  gap: 6px;
  margin: 22px 0 18px;
  border-bottom: 1px solid var(--border);
  flex-wrap: wrap;
}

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

.tab-btn:hover {
  background: var(--surface);
  color: var(--ink);
  border-color: transparent;
}

.tab-btn[aria-selected="true"] {
  background: transparent;
  color: var(--ink);
  border-bottom: 2px solid var(--ink);
}

/* Detail grid */
.specs-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(330px, 1fr));
  gap: 20px;
  margin-top: 8px;
}

.specs-card {
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  overflow: hidden;
}

.specs-card h2 {
  font-size: 0.98rem;
  margin: 0;
  padding: 14px 18px;
  background: var(--surface);
  border-bottom: 1px solid var(--border);
}

.specs-card table th {
  background: transparent;
  color: var(--ink-secondary);
  text-transform: none;
  letter-spacing: 0;
  font-weight: 500;
  font-size: 0.88rem;
  padding: 10px 16px;
}

.specs-card table td {
  font-weight: 600;
  padding: 10px 16px;
}

/* Modal */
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

.score-composite {
  display: inline-block;
  background: var(--accent-soft);
  color: var(--accent-dark);
  padding: 3px 12px;
  border-radius: var(--radius-pill);
  font-weight: 800;
}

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


EXPLORATEUR_JS = """\
(() => {
  const tbody = document.getElementById("table-explorateur");
  const compteur = document.getElementById("compteur-resultats");
  const selRegion = document.getElementById("filtre-region");
  const selRevenu = document.getElementById("filtre-revenu");
  const champRecherche = document.getElementById("recherche-pays");
  const selTri = document.getElementById("tri-indicateur");
  const btnPlus = document.getElementById("btn-charger-plus");
  const modal = document.getElementById("modal-detail");
  const modalContenu = document.getElementById("modal-contenu");
  const btnFermer = document.getElementById("btn-fermer-modal");

  let donnees = [];
  let limite = 15;

  function fmt(val, dec = 1) {
    return Number(val).toFixed(dec).replace(".", ",");
  }

  function scoreComposite(p) {
    const sPib = Math.min(p.GDP_CAPITA / 70000, 1) * 40;
    const sVie = Math.max(0, Math.min((p.LIFE_EXPECTANCY - 50) / 35, 1)) * 35;
    const sHci = Math.min(p.HUMAN_CAPITAL_INDEX, 1) * 25;
    return Number((sPib + sVie + sHci).toFixed(1));
  }

  function ouvrirModal(pays) {
    const score = scoreComposite(pays);
    modalContenu.innerHTML = `
      <h2 id="modal-titre">${pays.COUNTRY}</h2>
      <p class="sous-titre">${pays.REGION} · ${pays.INCOME_GROUP}</p>
      <p><strong>Score composite éco-social (calcul client) :</strong> <span class="score-composite">${fmt(score, 1)} / 100</span></p>
      <table>
        <tbody>
          <tr><td>PIB / habitant</td><td class="num">${fmt(pays.GDP_CAPITA, 1)} $</td></tr>
          <tr><td>Espérance de vie</td><td class="num">${fmt(pays.LIFE_EXPECTANCY, 1)} ans</td></tr>
          <tr><td>Indice de capital humain</td><td class="num">${fmt(pays.HUMAN_CAPITAL_INDEX, 3)}</td></tr>
          <tr><td>Inflation annuelle</td><td class="num">${fmt(pays.INFLATION, 2)} %</td></tr>
          <tr><td>Accès électricité</td><td class="num">${fmt(pays.ELECTRICITY_ACCESS, 1)} %</td></tr>
          <tr><td>Émissions CO2</td><td class="num">${fmt(pays.CO2_EMISSIONS, 2)} t/hab</td></tr>
        </tbody>
      </table>
      <p style="margin-top:14px;"><a class="btn" href="/pays/detail.html?slug=${pays.slug}">Ouvrir la fiche complète</a></p>
    `;
    modal.classList.add("ouverte");
  }

  btnFermer.addEventListener("click", () => modal.classList.remove("ouverte"));
  modal.addEventListener("click", (e) => {
    if (e.target === modal) modal.classList.remove("ouverte");
  });

  function afficher() {
    const reg = selRegion.value;
    const rev = selRevenu.value;
    const q = champRecherche.value.trim().toLowerCase();
    const tri = selTri.value;

    let liste = donnees.filter((p) => {
      if (reg !== "Toutes" && p.REGION !== reg) return false;
      if (rev !== "Tous" && p.INCOME_GROUP !== rev) return false;
      if (q && !p.COUNTRY.toLowerCase().includes(q)) return false;
      return true;
    });

    liste = [...liste].sort((a, b) => {
      if (tri === "country_asc") return a.COUNTRY.localeCompare(b.COUNTRY);
      if (tri === "life_desc") return b.LIFE_EXPECTANCY - a.LIFE_EXPECTANCY;
      if (tri === "inflation_desc") return b.INFLATION - a.INFLATION;
      if (tri === "co2_desc") return b.CO2_EMISSIONS - a.CO2_EMISSIONS;
      return b.GDP_CAPITA - a.GDP_CAPITA;
    });

    const visibles = liste.slice(0, limite);
    compteur.textContent = `${visibles.length} pays affiché(s) sur ${liste.length}`;

    if (visibles.length === 0) {
      tbody.innerHTML = '<tr><td colspan="7">Aucun pays ne correspond aux filtres sélectionnés.</td></tr>';
    } else {
      tbody.innerHTML = visibles.map((p, idx) => `
        <tr class="ligne-dyn" data-pays="${p.COUNTRY}" data-region="${p.REGION}" data-revenu="${p.INCOME_GROUP}">
          <td>${idx + 1}</td>
          <td><a class="lien-pays" href="/pays/detail.html?slug=${p.slug}">${p.COUNTRY}</a><span class="region-tag">${p.REGION}</span></td>
          <td>${p.INCOME_GROUP}</td>
          <td class="num col-pib">${fmt(p.GDP_CAPITA, 1)} $</td>
          <td class="num col-vie">${fmt(p.LIFE_EXPECTANCY, 1)} ans</td>
          <td class="num col-inf">${fmt(p.INFLATION, 2)} %</td>
          <td><button type="button" class="btn-secondaire btn-detail" data-slug="${p.slug}">Synthèse</button></td>
        </tr>
      `).join("");

      tbody.querySelectorAll(".btn-detail").forEach((btn) => {
        btn.addEventListener("click", () => {
          const pays = donnees.find((x) => x.slug === btn.dataset.slug);
          if (pays) ouvrirModal(pays);
        });
      });
    }

    if (visibles.length >= liste.length) {
      btnPlus.disabled = true;
      btnPlus.textContent = "Tous les pays sont affichés";
    } else {
      btnPlus.disabled = false;
      btnPlus.textContent = "Charger 15 pays supplémentaires";
    }
  }

  btnPlus.addEventListener("click", () => {
    limite += 15;
    afficher();
  });
  [selRegion, selRevenu, selTri].forEach((el) =>
    el.addEventListener("change", () => {
      limite = 15;
      afficher();
    })
  );
  champRecherche.addEventListener("input", () => {
    limite = 15;
    afficher();
  });

  setTimeout(() => {
    fetch("/api/indicators.json")
      .then((r) => r.json())
      .then((payload) => {
        donnees = payload.countries;
        afficher();
      })
      .catch(() => {
        tbody.innerHTML = '<tr><td colspan="7">Erreur de chargement des données.</td></tr>';
      });
  }, 250);
})();
"""


COMPARATEUR_JS = """\
(() => {
  const selA = document.getElementById("pays-a");
  const selB = document.getElementById("pays-b");
  const btnComparer = document.getElementById("btn-comparer");
  const zoneComp = document.getElementById("zone-comparaison");
  const tabs = document.querySelectorAll(".tab-btn");
  const btnIndice = document.getElementById("btn-indice-composite");
  const zoneIndice = document.getElementById("zone-indice");

  let donnees = [];
  let ongletActif = "macro";
  let comparaisonActive = false;

  const GROUPES = {
    macro: [
      ["GDP_CAPITA", "PIB / habitant ($)", 1],
      ["INFLATION", "Inflation (%)", 2],
      ["GROSS_SAVINGS", "Épargne brute (% PIB)", 1],
      ["EXPORTS_GOOD_SERVICES", "Exportations (% PIB)", 1],
      ["FOREIGN_INVESTMENT", "IDE entrants (% PIB)", 2],
    ],
    social: [
      ["LIFE_EXPECTANCY", "Espérance de vie (ans)", 1],
      ["HUMAN_CAPITAL_INDEX", "Indice de capital humain", 3],
      ["EDUCATION_EXPENDITURE", "Dépenses éducation (% PIB)", 2],
      ["FEMALE_LABOR_FORCE", "Participation femmes (%)", 1],
      ["FERTILITY_RATE", "Taux de fécondité", 2],
    ],
    energie: [
      ["CO2_EMISSIONS", "Émissions CO2 (t/hab)", 2],
      ["ELECTRICITY_ACCESS", "Accès électricité (%)", 1],
      ["URBAN_POPULATION", "Population urbaine (%)", 1],
      ["FUEL_EXPORTS", "Exportations combustibles (%)", 1],
      ["SURFACE_AREA", "Superficie (km²)", 0],
    ],
  };

  function fmt(val, dec) {
    return Number(val).toFixed(dec).replace(".", ",");
  }

  function afficherComparaison() {
    if (!comparaisonActive) return;
    const a = donnees.find((p) => p.slug === selA.value);
    const b = donnees.find((p) => p.slug === selB.value);
    if (!a || !b) return;

    const lignes = GROUPES[ongletActif].map(([cle, libelle, dec]) => {
      const diff = a[cle] - b[cle];
      const signe = diff >= 0 ? "+" : "";
      return `
        <tr class="ligne-comp" data-indicateur="${cle}">
          <td>${libelle}</td>
          <td class="num val-a">${fmt(a[cle], dec)}</td>
          <td class="num val-b">${fmt(b[cle], dec)}</td>
          <td class="num val-ecart">${signe}${fmt(diff, dec)}</td>
        </tr>
      `;
    }).join("");

    zoneComp.innerHTML = `
      <h3>${a.COUNTRY} vs ${b.COUNTRY}</h3>
      <table id="tableau-comparaison">
        <thead>
          <tr><th>Indicateur</th><th class="num">${a.COUNTRY}</th><th class="num">${b.COUNTRY}</th><th class="num">Écart (A - B)</th></tr>
        </thead>
        <tbody>${lignes}</tbody>
      </table>
    `;
  }

  tabs.forEach((btn) => {
    btn.addEventListener("click", () => {
      ongletActif = btn.dataset.tab;
      tabs.forEach((t) => t.setAttribute("aria-selected", String(t === btn)));
      afficherComparaison();
    });
  });

  btnComparer.addEventListener("click", () => {
    comparaisonActive = true;
    afficherComparaison();
  });

  btnIndice.addEventListener("click", () => {
    const scores = donnees.map((p) => {
      const sPib = Math.min(p.GDP_CAPITA / 70000, 1) * 40;
      const sVie = Math.max(0, Math.min((p.LIFE_EXPECTANCY - 50) / 35, 1)) * 35;
      const sHci = Math.min(p.HUMAN_CAPITAL_INDEX, 1) * 25;
      return {
        country: p.COUNTRY,
        region: p.REGION,
        score: Number((sPib + sVie + sHci).toFixed(2)),
      };
    });
    scores.sort((x, y) => y.score - x.score || x.country.localeCompare(y.country));
    const top10 = scores.slice(0, 10);

    zoneIndice.innerHTML = `
      <table id="table-indice-composite">
        <thead><tr><th>Rang</th><th>Pays</th><th>Région</th><th class="num">Indice synthétique (/100)</th></tr></thead>
        <tbody>
          ${top10.map((item, i) => `
            <tr class="ligne-indice" data-pays="${item.country}">
              <td>${i + 1}</td>
              <td>${item.country}</td>
              <td>${item.region}</td>
              <td class="num col-score">${fmt(item.score, 2)}</td>
            </tr>
          `).join("")}
        </tbody>
      </table>
    `;
  });

  fetch("/api/indicators.json")
    .then((r) => r.json())
    .then((payload) => {
      donnees = [...payload.countries].sort((a, b) => a.COUNTRY.localeCompare(b.COUNTRY));
      const options = donnees.map((p) => `<option value="${p.slug}">${p.COUNTRY}</option>`).join("");
      selA.innerHTML = options;
      selB.innerHTML = options;
      selA.value = "france";
      selB.value = "germany";
    });
})();
"""


PAYS_DETAIL_JS = """\
(() => {
  const conteneur = document.getElementById("fiche-pays-conteneur");
  const filPays = document.getElementById("fil-pays");
  const params = new URLSearchParams(window.location.search);
  const slug = (params.get("slug") || "").trim().toLowerCase();

  function fmt(val, dec = 1) {
    const fixed = Number(val).toFixed(dec);
    const [ent, decPart] = fixed.split(".");
    const entSep = ent.replace(/\\B(?=(\\d{3})+(?!\\d))/g, " ");
    return decPart !== undefined ? `${entSep},${decPart}` : entSep;
  }

  fetch("/api/indicators.json")
    .then((r) => r.json())
    .then((payload) => {
      const pays = payload.countries.find((p) => p.slug === slug) || (!slug ? payload.countries[0] : null);
      if (!pays) {
        conteneur.innerHTML = `<div class="panel"><h1>Pays introuvable</h1><p>Aucun pays ne correspond au paramètre <code>slug=${slug}</code>.</p><p><a class="btn" href="/pays/page-1.html">Retour au catalogue</a></p></div>`;
        return;
      }

      document.title = `${pays.COUNTRY} | EconIndicators`;
      if (filPays) filPays.textContent = pays.COUNTRY;

      conteneur.innerHTML = `
        <article class="fiche-pays" data-pays="${pays.COUNTRY}" data-region="${pays.REGION}" data-revenu="${pays.INCOME_GROUP}">
          <section class="hero">
            <div>
              <h1>${pays.COUNTRY}</h1>
              <div class="hero-pills">
                <span class="meta-pill accent">Rang #${pays.RANK_GDP} PIB / hab.</span>
                <span class="meta-pill">${pays.REGION}</span>
                <span class="meta-pill">${pays.INCOME_GROUP}</span>
              </div>
            </div>
            <div class="hero-actions">
              <a class="btn btn-secondaire" href="/pays/page-1.html">← Retour au catalogue</a>
            </div>
          </section>

          <section class="kpi-grid">
            <div class="kpi-card"><div class="kpi-label">PIB / habitant</div><div class="kpi-val">${fmt(pays.GDP_CAPITA, 1)} $</div><div class="kpi-sub">Rang mondial #${pays.RANK_GDP}</div></div>
            <div class="kpi-card"><div class="kpi-label">Espérance de vie</div><div class="kpi-val">${fmt(pays.LIFE_EXPECTANCY, 1)} ans</div><div class="kpi-sub">Capital humain : ${fmt(pays.HUMAN_CAPITAL_INDEX, 3)}</div></div>
            <div class="kpi-card"><div class="kpi-label">Inflation annuelle</div><div class="kpi-val">${fmt(pays.INFLATION, 2)} %</div><div class="kpi-sub">Épargne brute : ${fmt(pays.GROSS_SAVINGS, 1)} %</div></div>
            <div class="kpi-card"><div class="kpi-label">Émissions CO2</div><div class="kpi-val">${fmt(pays.CO2_EMISSIONS, 2)} t</div><div class="kpi-sub">Électricité : ${fmt(pays.ELECTRICITY_ACCESS, 1)} %</div></div>
          </section>

          <div class="specs-grid">
            <section class="specs-card">
              <h2>Macroéconomie et commerce extérieur</h2>
              <table class="specs">
                <tbody>
                  <tr><th>PIB par habitant</th><td class="num" data-indicateur="GDP_CAPITA">${fmt(pays.GDP_CAPITA, 2)} $</td></tr>
                  <tr><th>Inflation annuelle</th><td class="num" data-indicateur="INFLATION">${fmt(pays.INFLATION, 2)} %</td></tr>
                  <tr><th>Épargne brute (% PIB)</th><td class="num" data-indicateur="GROSS_SAVINGS">${fmt(pays.GROSS_SAVINGS, 2)} %</td></tr>
                  <tr><th>Exportations biens et services (% PIB)</th><td class="num" data-indicateur="EXPORTS_GOOD_SERVICES">${fmt(pays.EXPORTS_GOOD_SERVICES, 2)} %</td></tr>
                  <tr><th>Investissements directs étrangers (% PIB)</th><td class="num" data-indicateur="FOREIGN_INVESTMENT">${fmt(pays.FOREIGN_INVESTMENT, 2)} %</td></tr>
                  <tr><th>Importations manufacturières (%)</th><td class="num" data-indicateur="MANUFACTURE_IMPORTS">${fmt(pays.MANUFACTURE_IMPORTS, 2)} %</td></tr>
                  <tr><th>Emploi dans les services (%)</th><td class="num" data-indicateur="SERVICE_EMPLOYMENT">${fmt(pays.SERVICE_EMPLOYMENT, 2)} %</td></tr>
                </tbody>
              </table>
            </section>

            <section class="specs-card">
              <h2>Démographie et capital humain</h2>
              <table class="specs">
                <tbody>
                  <tr><th>Espérance de vie</th><td class="num" data-indicateur="LIFE_EXPECTANCY">${fmt(pays.LIFE_EXPECTANCY, 2)} ans</td></tr>
                  <tr><th>Indice de capital humain (0–1)</th><td class="num" data-indicateur="HUMAN_CAPITAL_INDEX">${fmt(pays.HUMAN_CAPITAL_INDEX, 3)}</td></tr>
                  <tr><th>Dépenses d'éducation (% PIB)</th><td class="num" data-indicateur="EDUCATION_EXPENDITURE">${fmt(pays.EDUCATION_EXPENDITURE, 2)} %</td></tr>
                  <tr><th>Participation des femmes (%)</th><td class="num" data-indicateur="FEMALE_LABOR_FORCE">${fmt(pays.FEMALE_LABOR_FORCE, 2)} %</td></tr>
                  <tr><th>Population âgée de 65 ans et plus</th><td class="num" data-indicateur="POPULATION_65_ABOVE">${fmt(pays.POPULATION_65_ABOVE, 2)} %</td></tr>
                  <tr><th>Taux de fécondité</th><td class="num" data-indicateur="FERTILITY_RATE">${fmt(pays.FERTILITY_RATE, 2)}</td></tr>
                </tbody>
              </table>
            </section>

            <section class="specs-card">
              <h2>Environnement et infrastructures</h2>
              <table class="specs">
                <tbody>
                  <tr><th>Émissions de CO2 par habitant</th><td class="num" data-indicateur="CO2_EMISSIONS">${fmt(pays.CO2_EMISSIONS, 2)} t</td></tr>
                  <tr><th>Accès à l'électricité</th><td class="num" data-indicateur="ELECTRICITY_ACCESS">${fmt(pays.ELECTRICITY_ACCESS, 2)} %</td></tr>
                  <tr><th>Population urbaine</th><td class="num" data-indicateur="URBAN_POPULATION">${fmt(pays.URBAN_POPULATION, 2)} %</td></tr>
                  <tr><th>Exportations de combustibles (%)</th><td class="num" data-indicateur="FUEL_EXPORTS">${fmt(pays.FUEL_EXPORTS, 2)} %</td></tr>
                  <tr><th>Superficie</th><td class="num" data-indicateur="SURFACE_AREA">${fmt(pays.SURFACE_AREA, 0)} km²</td></tr>
                </tbody>
              </table>
            </section>
          </div>
        </article>
      `;
    })
    .catch(() => {
      conteneur.innerHTML = '<div class="panel"><p>Erreur de chargement de la fiche pays.</p></div>';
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
  <title>{escape(titre)} | EconIndicators</title>
  <link rel="stylesheet" href="/assets/style.css">
</head>
<body>
  <header>
    <a class="brand" href="/"><span class="brand-mark">EI</span>EconIndicators<small>Observatoire d'indicateurs économiques (167 pays)</small></a>
    <nav>
      <a href="/"{cls("accueil")}>Synthèse</a>
      <a href="/pays/page-1.html"{cls("pays")}>Catalogue</a>
      <a href="/explorateur.html"{cls("explorateur")}>Explorateur</a>
      <a href="/comparateur.html"{cls("comparateur")}>Comparateur</a>
      <a href="/api/indicators.json">JSON</a>
    </nav>
  </header>
  <main>
{corps}
  </main>
  <footer>
    <span>EconIndicators — Jeu de données <code>indicators.csv</code> (167 économies, 24 variables)</span>
    <span><a href="/robots.txt">robots.txt</a> · <a href="/sitemap.xml">sitemap.xml</a> · <a href="/api/regions.json">regions.json</a></span>
  </footer>
  {extra_js}
</body>
</html>
"""


def charger_donnees() -> list[dict]:
    lignes = []
    with CSV_SOURCE.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            item = {
                "COUNTRY": row["COUNTRY"].strip(),
                "slug": slugify(row["COUNTRY"].strip()),
                "REGION": row["REGION"].strip(),
                "INCOME_GROUP": row["INCOME_GROUP"].strip(),
            }
            for col in NUMERIC_FIELDS:
                item[col] = float(row[col])
            lignes.append(item)
    lignes.sort(key=lambda r: (-r["GDP_CAPITA"], r["COUNTRY"]))
    for idx, item in enumerate(lignes, start=1):
        item["RANK_GDP"] = idx
    return lignes


def generer() -> None:
    donnees = charger_donnees()
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    (OUT_DIR / "assets").mkdir(parents=True)
    (OUT_DIR / "api").mkdir(parents=True)
    (OUT_DIR / "pays").mkdir(parents=True)

    (OUT_DIR / "assets" / "style.css").write_text(STYLE_CSS, encoding="utf-8", newline="\n")
    (OUT_DIR / "assets" / "explorateur.js").write_text(EXPLORATEUR_JS, encoding="utf-8", newline="\n")
    (OUT_DIR / "assets" / "comparateur.js").write_text(COMPARATEUR_JS, encoding="utf-8", newline="\n")
    (OUT_DIR / "assets" / "pays-detail.js").write_text(PAYS_DETAIL_JS, encoding="utf-8", newline="\n")

    # Fichiers Netlify et métadonnées
    (OUT_DIR / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nAllow: /pays/\nAllow: /api/\nDisallow: /prive/\nSitemap: https://econ-indicators.netlify.app/sitemap.xml\n",
        encoding="utf-8",
        newline="\n",
    )
    (OUT_DIR / "_headers").write_text(
        "/api/*\n  Content-Type: application/json; charset=utf-8\n  Access-Control-Allow-Origin: *\n",
        encoding="utf-8",
        newline="\n",
    )
    (OUT_DIR / "404.html").write_text(
        layout_html("Page introuvable", '<h1>404 — Ressource introuvable</h1><p>La page demandée n\'existe pas sur EconIndicators.</p><p><a class="btn" href="/">Retour à l\'accueil</a></p>'),
        encoding="utf-8",
        newline="\n",
    )

    # Agrégats par région
    regions_map: dict[str, list[dict]] = {}
    for p in donnees:
        regions_map.setdefault(p["REGION"], []).append(p)

    regions_stats = []
    for reg in sorted(regions_map):
        groupe = regions_map[reg]
        regions_stats.append({
            "region": reg,
            "nb_pays": len(groupe),
            "pib_hab_moyen": round(sum(x["GDP_CAPITA"] for x in groupe) / len(groupe), 1),
            "esperance_vie_moy": round(sum(x["LIFE_EXPECTANCY"] for x in groupe) / len(groupe), 1),
            "inflation_moy": round(sum(x["INFLATION"] for x in groupe) / len(groupe), 2),
            "co2_moy": round(sum(x["CO2_EMISSIONS"] for x in groupe) / len(groupe), 2),
        })

    # API JSON statiques
    (OUT_DIR / "api" / "indicators.json").write_text(
        json.dumps({"dataset": "indicators.csv", "count": len(donnees), "countries": donnees}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    (OUT_DIR / "api" / "regions.json").write_text(
        json.dumps({"count": len(regions_stats), "regions": regions_stats}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    # Accueil (index.html)
    pib_median = statistics.median(p["GDP_CAPITA"] for p in donnees)
    vie_moy = sum(p["LIFE_EXPECTANCY"] for p in donnees) / len(donnees)
    co2_moy = sum(p["CO2_EMISSIONS"] for p in donnees) / len(donnees)

    lignes_reg_html = "\n".join(
        f"""\
        <tr class="ligne-region" data-region="{escape(r['region'])}">
          <td>{escape(r['region'])}</td>
          <td class="num">{r['nb_pays']}</td>
          <td class="num">{fmt_fr(r['pib_hab_moyen'], 1)} $</td>
          <td class="num">{fmt_fr(r['esperance_vie_moy'], 1)} ans</td>
          <td class="num">{fmt_fr(r['inflation_moy'], 2)} %</td>
          <td class="num">{fmt_fr(r['co2_moy'], 2)} t</td>
        </tr>"""
        for r in regions_stats
    )

    corps_accueil = f"""\
    <section class="hero">
      <div>
        <h1>Indicateurs économiques mondiaux</h1>
        <p class="sous-titre">Jeu de données <code>indicators.csv</code> structuré pour l'exploration et le web scraping : pages HTML paginées, fiches pays, API JSON et interfaces dynamiques JavaScript.</p>
        <div class="hero-pills">
          <span class="meta-pill accent">167 économies</span>
          <span class="meta-pill">24 variables</span>
          <span class="meta-pill">7 régions</span>
          <span class="meta-pill">HTML · JSON · JS</span>
        </div>
      </div>
      <div class="hero-actions">
        <a class="btn" href="/pays/page-1.html">Parcourir le catalogue</a>
        <a class="btn btn-secondaire" href="/api/indicators.json">Télécharger JSON</a>
      </div>
    </section>

    <section class="kpi-grid">
      <div class="kpi-card"><div class="kpi-label">Économies suivies</div><div class="kpi-val">{len(donnees)}</div><div class="kpi-sub">9 pages HTML · fiche dynamique JS</div></div>
      <div class="kpi-card"><div class="kpi-label">PIB / hab. médian</div><div class="kpi-val">{fmt_fr(pib_median, 1)} $</div><div class="kpi-sub">Parité de pouvoir d'achat</div></div>
      <div class="kpi-card"><div class="kpi-label">Espérance de vie moy.</div><div class="kpi-val">{fmt_fr(vie_moy, 1)} ans</div><div class="kpi-sub">Moyenne non pondérée</div></div>
      <div class="kpi-card"><div class="kpi-label">CO2 moyen / hab.</div><div class="kpi-val">{fmt_fr(co2_moy, 2)} t</div><div class="kpi-sub">Émissions par habitant</div></div>
    </section>

    <section class="cards-grid">
      <div class="dataset-card">
        <div>
          <span class="card-kicker">HTML statique</span>
          <h2>Catalogue paginé des 167 pays</h2>
          <p>9 pages HTML avec badges de revenu imbriqués, alertes inflation optionnelles et lien vers la fiche dynamique <code>/pays/detail.html?slug=...</code>.</p>
        </div>
        <div class="card-footer">
          <span>/pays/page-1.html</span>
          <a class="btn btn-secondaire" href="/pays/page-1.html">Ouvrir</a>
        </div>
      </div>
      <div class="dataset-card">
        <div>
          <span class="card-kicker">JavaScript · DOM</span>
          <h2>Explorateur interactif</h2>
          <p>Tableau chargé côté client après <code>fetch()</code>, bouton « Charger plus », filtres combinés et modale avec score calculé.</p>
        </div>
        <div class="card-footer">
          <span>/explorateur.html</span>
          <a class="btn btn-secondaire" href="/explorateur.html">Ouvrir</a>
        </div>
      </div>
      <div class="dataset-card">
        <div>
          <span class="card-kicker">JavaScript · Calcul client</span>
          <h2>Comparateur &amp; indice synthétique</h2>
          <p>Comparaison multi-onglets de deux économies et classement Top 10 calculé uniquement dans le navigateur.</p>
        </div>
        <div class="card-footer">
          <span>/comparateur.html</span>
          <a class="btn btn-secondaire" href="/comparateur.html">Ouvrir</a>
        </div>
      </div>
    </section>

    <h2>Synthèse par région</h2>
    <div class="table-wrap">
      <table id="table-regions">
        <thead>
          <tr><th>Région</th><th class="num">Pays</th><th class="num">PIB / hab. moyen</th><th class="num">Espérance de vie</th><th class="num">Inflation moy.</th><th class="num">CO2 / hab.</th></tr>
        </thead>
        <tbody>
{lignes_reg_html}
        </tbody>
        <tfoot>
          <tr><td>Monde (total / moyenne)</td><td class="num">{len(donnees)}</td><td class="num">{fmt_fr(sum(x['GDP_CAPITA'] for x in donnees)/len(donnees), 1)} $</td><td class="num">{fmt_fr(vie_moy, 1)} ans</td><td class="num">{fmt_fr(sum(x['INFLATION'] for x in donnees)/len(donnees), 2)} %</td><td class="num">{fmt_fr(co2_moy, 2)} t</td></tr>
        </tfoot>
      </table>
    </div>"""
    (OUT_DIR / "index.html").write_text(layout_html("Accueil", corps_accueil, actif="accueil"), encoding="utf-8", newline="\n")

    # Pages paginées /pays/page-1.html .. page-9.html
    nb_pages = (len(donnees) + PER_PAGE - 1) // PER_PAGE
    for num_page in range(1, nb_pages + 1):
        debut = (num_page - 1) * PER_PAGE
        lot = donnees[debut : debut + PER_PAGE]
        tr_list = []
        for p in lot:
            lib_tend, cls_tend = tendance_inflation(p["INFLATION"])
            alerte = '<span class="alerte-inflation">Alerte</span>' if p["INFLATION"] >= 10.0 else ""
            tr_list.append(
                f"""\
        <tr class="ligne-pays" data-rang="{p['RANK_GDP']}" data-pays="{escape(p['COUNTRY'])}" data-region="{escape(p['REGION'])}" data-revenu="{escape(p['INCOME_GROUP'])}">
          <td class="num col-rang">{p['RANK_GDP']}</td>
          <td><a class="lien-pays" href="/pays/detail.html?slug={p['slug']}">{escape(p['COUNTRY'])}</a><small class="region-tag">{escape(p['REGION'])}</small></td>
          <td class="num col-pib"><span class="valeur-pib">{fmt_fr(p['GDP_CAPITA'], 1)} $</span><span class="badge-revenu">{escape(p['INCOME_GROUP'])}</span></td>
          <td class="num col-inflation"><span class="valeur-inflation">{fmt_fr(p['INFLATION'], 2)} %</span><span class="tag-tendance {cls_tend}">{lib_tend}</span>{alerte}</td>
          <td class="num col-esperance">{fmt_fr(p['LIFE_EXPECTANCY'], 1)} ans</td>
          <td class="num col-co2">{fmt_fr(p['CO2_EMISSIONS'], 2)} t</td>
        </tr>"""
            )

        nav_liens = []
        if num_page > 1:
            nav_liens.append(f'<a class="precedent" href="/pays/page-{num_page - 1}.html">Précédent</a>')
        nav_liens.append(f'<span class="page-courante">Page {num_page} / {nb_pages}</span>')
        if num_page < nb_pages:
            nav_liens.append(f'<a class="suivant" href="/pays/page-{num_page + 1}.html">Suivant</a>')

        corps_page = f"""\
    <div class="breadcrumb"><a href="/">Synthèse</a><span>/</span><span>Catalogue pays</span></div>
    <h1>Catalogue des économies — Page {num_page} / {nb_pages}</h1>
    <p class="sous-titre">Classement par PIB par habitant décroissant (rangs {debut + 1} à {debut + len(lot)} sur {len(donnees)}).</p>
    <div class="table-wrap">
      <table class="table-indicateurs">
        <thead>
          <tr>
            <th class="num">Rang</th>
            <th>Pays et région</th>
            <th class="num">PIB / hab. et revenu</th>
            <th class="num">Inflation</th>
            <th class="num">Espérance de vie</th>
            <th class="num">CO2 / hab.</th>
          </tr>
        </thead>
        <tbody>
{chr(10).join(tr_list)}
        </tbody>
      </table>
    </div>
    <nav class="pagination" aria-label="Pagination du catalogue">
      {' '.join(nav_liens)}
    </nav>"""
        (OUT_DIR / "pays" / f"page-{num_page}.html").write_text(
            layout_html(f"Catalogue pays — Page {num_page}", corps_page, actif="pays"),
            encoding="utf-8",
            newline="\n",
        )

    # Fiche pays dynamique unique /pays/detail.html?slug=<slug>
    corps_detail = """\
    <div class="breadcrumb"><a href="/">Synthèse</a><span>/</span><a href="/pays/page-1.html">Catalogue</a><span>/</span><span id="fil-pays">Fiche pays</span></div>
    <div id="fiche-pays-conteneur">
      <div class="panel"><p class="sous-titre" style="margin:0;">Chargement de la fiche pays depuis <code>/api/indicators.json</code>...</p></div>
    </div>"""
    (OUT_DIR / "pays" / "detail.html").write_text(
        layout_html("Fiche pays", corps_detail, actif="pays", extra_js='<script src="/assets/pays-detail.js"></script>'),
        encoding="utf-8",
        newline="\n",
    )

    # Page Explorateur dynamique (JS)
    opts_regions = "\n".join(
        f'          <option value="{escape(r["region"])}">{escape(r["region"])}</option>'
        for r in regions_stats
    )
    incomes = ["High income", "Upper middle income", "Lower middle income", "Low income"]
    opts_incomes = "\n".join(f'          <option value="{inc}">{inc}</option>' for inc in incomes)

    corps_explorateur = f"""\
    <h1>Explorateur interactif (rendu JavaScript)</h1>
    <p class="sous-titre">Les lignes de ce tableau ne figurent pas dans le HTML initial : elles sont chargées côté client via <code>fetch("/api/indicators.json")</code>.</p>

    <div class="barre-filtres">
      <div class="champ">
        <label for="filtre-region">Région</label>
        <select id="filtre-region" aria-label="Région">
          <option value="Toutes">Toutes</option>
{opts_regions}
        </select>
      </div>
      <div class="champ">
        <label for="filtre-revenu">Groupe de revenu</label>
        <select id="filtre-revenu" aria-label="Groupe de revenu">
          <option value="Tous">Tous</option>
{opts_incomes}
        </select>
      </div>
      <div class="champ">
        <label for="recherche-pays">Rechercher un pays</label>
        <input id="recherche-pays" type="search" aria-label="Rechercher un pays" placeholder="Ex. France, Japan...">
      </div>
      <div class="champ">
        <label for="tri-indicateur">Trier par</label>
        <select id="tri-indicateur" aria-label="Trier par">
          <option value="gdp_desc">PIB / habitant (décroissant)</option>
          <option value="life_desc">Espérance de vie (décroissant)</option>
          <option value="inflation_desc">Inflation (décroissant)</option>
          <option value="co2_desc">CO2 / habitant (décroissant)</option>
          <option value="country_asc">Pays (A → Z)</option>
        </select>
      </div>
    </div>

    <p id="compteur-resultats" class="sous-titre">Chargement...</p>
    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>#</th>
            <th>Pays</th>
            <th>Revenu</th>
            <th class="num">PIB / hab.</th>
            <th class="num">Espérance de vie</th>
            <th class="num">Inflation</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody id="table-explorateur">
          <tr class="chargement"><td colspan="7">Chargement des données économiques...</td></tr>
        </tbody>
      </table>
    </div>

    <div class="pagination">
      <button id="btn-charger-plus" type="button">Charger 15 pays supplémentaires</button>
    </div>

    <div id="modal-detail" class="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="modal-titre">
      <div class="modal-box">
        <div id="modal-contenu"></div>
        <div style="margin-top:16px; text-align:right;">
          <button id="btn-fermer-modal" type="button" class="btn-secondaire">Fermer</button>
        </div>
      </div>
    </div>"""
    (OUT_DIR / "explorateur.html").write_text(
        layout_html("Explorateur interactif", corps_explorateur, actif="explorateur", extra_js='<script src="/assets/explorateur.js"></script>'),
        encoding="utf-8",
        newline="\n",
    )

    # Page Comparateur multi-onglets & Indice synthétique (JS)
    corps_comparateur = """\
    <h1>Comparateur économique et indice synthétique</h1>
    <p class="sous-titre">Sélectionnez deux pays pour générer le tableau comparatif par onglets, ou calculez l'indice composite côté client.</p>

    <div class="barre-filtres">
      <div class="champ">
        <label for="pays-a">Pays A</label>
        <select id="pays-a" aria-label="Pays A"></select>
      </div>
      <div class="champ">
        <label for="pays-b">Pays B</label>
        <select id="pays-b" aria-label="Pays B"></select>
      </div>
      <div>
        <button id="btn-comparer" type="button">Comparer les deux économies</button>
      </div>
    </div>

    <div class="tabs" role="tablist" aria-label="Thématiques comparées">
      <button type="button" class="tab-btn" role="tab" data-tab="macro" aria-selected="true">Macroéconomie</button>
      <button type="button" class="tab-btn" role="tab" data-tab="social" aria-selected="false">Capital humain &amp; Social</button>
      <button type="button" class="tab-btn" role="tab" data-tab="energie" aria-selected="false">Énergie &amp; Environnement</button>
    </div>

    <section id="zone-comparaison" class="panel">
      <p class="sous-titre" style="margin:0;">Choisissez deux pays puis cliquez sur « Comparer les deux économies ».</p>
    </section>

    <section class="panel" style="margin-top:24px;">
      <h2>Indice synthétique éco-social (calculé uniquement côté client)</h2>
      <p>Formule calculée en JavaScript dans le navigateur (40 % PIB/hab + 35 % Espérance de vie + 25 % Capital humain) : ce classement n'existe pas dans les fichiers JSON bruts.</p>
      <p><button id="btn-indice-composite" type="button">Calculer le Top 10 de l'indice synthétique</button></p>
      <div id="zone-indice"></div>
    </section>"""
    (OUT_DIR / "comparateur.html").write_text(
        layout_html("Comparateur économique", corps_comparateur, actif="comparateur", extra_js='<script src="/assets/comparateur.js"></script>'),
        encoding="utf-8",
        newline="\n",
    )

    # Sitemap XML
    urls_sitemap = [
        "https://econ-indicators.netlify.app/",
        "https://econ-indicators.netlify.app/explorateur.html",
        "https://econ-indicators.netlify.app/comparateur.html",
        *[f"https://econ-indicators.netlify.app/pays/page-{i}.html" for i in range(1, nb_pages + 1)],
    ]
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls_sitemap)
        + "</urlset>\n"
    )
    (OUT_DIR / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    generer()
    nb = sum(1 for p in OUT_DIR.rglob("*") if p.is_file())
    print(f"Site econ-indicators généré dans {OUT_DIR} ({nb} fichiers)")
