#!/usr/bin/env python3
"""Serveur HTTP local pour le site CycleMarché (cours Web scraping : Requests et Playwright).

Usage :
    python3 donnees/cyclemarche_site/lancer_serveur.py
    python3 donnees/cyclemarche_site/lancer_serveur.py --port 8765
"""

import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import parse_qs, urlparse


SITE_DIR = Path(__file__).resolve().parent / "www"


class CycleMarcheHandler(SimpleHTTPRequestHandler):
    """Sert les fichiers statiques de www/ et deux endpoints dynamiques de démonstration."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(SITE_DIR), **kwargs)

    def _envoyer_json(self, code_http: int, donnees: dict) -> None:
        corps = json.dumps(donnees, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(code_http)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)

        # Endpoint 1 : filtrage par paramètres d'URL (?categorie=VAE&en_stock=oui)
        if parsed.path == "/api/produits":
            catalogue = json.loads((SITE_DIR / "api" / "catalogue.json").read_text(encoding="utf-8"))
            produits = catalogue["produits"]
            params = parse_qs(parsed.query)

            if "categorie" in params:
                cat_voulue = params["categorie"][0]
                produits = [p for p in produits if p["categorie"] == cat_voulue]

            if params.get("en_stock", [""])[0].lower() in ("oui", "true", "1"):
                produits = [p for p in produits if p["stock"] == "En stock"]

            self._envoyer_json(200, {"total": len(produits), "produits": produits})
            return

        # Endpoint 2 : vérification d'en-tête HTTP (403 sans X-Partenaire: velocite)
        if parsed.path == "/export-partenaire":
            jeton = self.headers.get("X-Partenaire", "")
            if jeton != "velocite":
                self._envoyer_json(
                    403,
                    {
                        "erreur": "Accès refusé",
                        "detail": "En-tête X-Partenaire requis pour accéder à cet export.",
                    },
                )
                return
            self._envoyer_json(
                200,
                {
                    "partenaire": "Velocite France",
                    "statut": "autorise",
                    "nb_produits_catalogue": 15,
                    "nb_offres_flash": 12,
                },
            )
            return

        super().do_GET()


def main() -> None:
    parser = argparse.ArgumentParser(description="Lance le serveur local CycleMarché.")
    parser.add_argument("--host", default="127.0.0.1", help="Adresse d'écoute (défaut : 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8765, help="Port d'écoute (défaut : 8765)")
    args = parser.parse_args()

    if not SITE_DIR.exists():
        raise SystemExit(
            "Le dossier www/ est introuvable. Lancez d'abord : "
            "python3 donnees/cyclemarche_site/generer_site.py"
        )

    serveur = ThreadingHTTPServer((args.host, args.port), CycleMarcheHandler)
    print(f"Serveur CycleMarché démarré sur http://{args.host}:{args.port}")
    print("Appuyez sur Ctrl+C pour arrêter le serveur.")
    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        print("\nServeur arrêté.")
    finally:
        serveur.server_close()


if __name__ == "__main__":
    main()
