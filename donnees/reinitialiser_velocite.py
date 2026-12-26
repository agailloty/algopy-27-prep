#!/usr/bin/env python3
"""Régénère à l'identique le dossier de travail et l'archive ZIP de VéloCité France.

Usage :
    python3 donnees/reinitialiser_velocite.py
"""

from pathlib import Path
import shutil
import zipfile


BASE_DIR = Path(__file__).resolve().parent / "velocite_france"


README_ENTREPRISE = """\
============================================================
VELOCITE FRANCE — DOSSIER DE TRAVAIL T1 2026 (JANVIER - MARS)
============================================================

Contexte :
VéloCité France exploite 5 agences (Bordeaux, Lille, Lyon, Marseille, Nantes)
spécialisées dans la vente et la maintenance de vélos électriques et accessoires.

Problèmes concrets à résoudre avec Python :
1. vrac_depot/   : fichiers déposés en vrac, noms incohérents, fichiers .tmp.
2. agences/      : 15 exports CSV mensuels éclatés dans 5 sous-dossiers, avec
                   quelques lignes corrompues ou annulées.
3. logistique/   : écarts entre les commandes expédiées et facturées.
4. logs_bornes/  : journaux de bornes de recharge répartis par mois.
5. imports/      : archive ZIP envoyée par le prestataire SAV.
6. exports/      : dossier de sortie pour vos fichiers propres et rapports.

Pour repartir d'un état propre à tout moment :
    python3 donnees/reinitialiser_velocite.py
"""


CATALOGUE_CSV = """\
sku;nom;categorie;prix_ht;tva_pct;stock_securite
VAE-URB-01;VAE Urbain City 28;VAE;1450.00;20;4
VAE-VTC-02;VAE Tout-Chemin Explorer;VAE;1890.00;20;3
VAE-CARGO-01;VAE Cargo Famille Longtail;VAE;2850.00;20;2
VAE-PLI-01;VAE Pliant Metro Compact;VAE;1290.00;20;4
VEL-VIL-01;Velo Ville Classique 7V;Velo Classique;520.00;20;6
VEL-GRA-02;Velo Gravel Aventure;Velo Classique;980.00;20;3
ACC-CAS-01;Casque Urbain LED;Accessoire;65.00;20;15
ACC-ANT-02;Antivol U Haute Securite;Accessoire;79.00;20;12
ACC-SAC-03;Sacoche Etanche 20L;Accessoire;55.00;20;10
ACC-POM-04;Pompe Pied Manometre;Accessoire;38.00;20;10
BAT-500-01;Batterie Lithium 500Wh;Batterie & Charge;490.00;20;5
BAT-CHG-02;Chargeur Rapide 4A;Batterie & Charge;95.00;20;8
"""


AGENCES_TXT = """\
code;ville;responsable;objectif_t1_ht
AG-BDX;Bordeaux;Claire Moreau;32000.00
AG-LIL;Lille;Karim Benali;26000.00
AG-LYO;Lyon;Sophie Laurent;38000.00
AG-MRS;Marseille;Thomas Girard;29000.00
AG-NTE;Nantes;Nadia Petit;24000.00
"""


VRAC_FICHIERS = {
    "NOTE_URGENTE_lyon.txt": (
        "  client :  Mairie de Villeurbanne | produit : vae urbain city "
        "| quantite : 3 | prix_ht : 1450.00 | remise : 10%  \n"
    ),
    "FACT_2026-01_nantes_014.txt": (
        "FACTURE 014 - AGENCE NANTES\n"
        "Date : 2026-01-19\n"
        "Client : Cabinet Atlantique\n"
        "Montant HT : 2900.00 EUR\n"
        "Statut : PAYEE\n"
    ),
    "FACT_2026-02_LILLE_021.txt": (
        "FACTURE 021 - AGENCE LILLE\n"
        "Date : 2026-02-11\n"
        "Client : Association Nord Mobilite\n"
        "Montant HT : 3780.00 EUR\n"
        "Statut : PAYEE\n"
    ),
    "fact_2026-03_marseille_033.txt": (
        "FACTURE 033 - AGENCE MARSEILLE\n"
        "Date : 2026-03-08\n"
        "Client : Hotel Vieux Port\n"
        "Montant HT : 5700.00 EUR\n"
        "Statut : EN ATTENTE\n"
    ),
    "FACT_2026-03_bordeaux_040.txt": (
        "FACTURE 040 - AGENCE BORDEAUX\n"
        "Date : 2026-03-22\n"
        "Client : Domaine Garonne\n"
        "Montant HT : 1890.00 EUR\n"
        "Statut : PAYEE\n"
    ),
    "devis_2026-01_LYON_001.txt": (
        "DEVIS 001 - AGENCE LYON\n"
        "Client : Lycee Ampère\n"
        "Objet : Flotte 4 VAE Urbain City\n"
        "Montant estime HT : 5800.00 EUR\n"
    ),
    "devis_2026-02_bordeaux_002.txt": (
        "DEVIS 002 - AGENCE BORDEAUX\n"
        "Client : Startup Quai Sud\n"
        "Objet : 2 VAE Pliants + 2 Antivols\n"
        "Montant estime HT : 2738.00 EUR\n"
    ),
    "devis_2026-03_marseille_009.txt": (
        "DEVIS 009 - AGENCE MARSEILLE\n"
        "Client : Camping Calanques\n"
        "Objet : 5 Velo Ville Classique\n"
        "Montant estime HT : 2600.00 EUR\n"
    ),
    "rapport_2026-01_lyon.csv": (
        "jour;ca_ht\n"
        "lundi;1450.00\n"
        "mardi;2890.50\n"
        "mercredi;980.00\n"
        "jeudi;3420.00\n"
        "vendredi;1910.50\n"
    ),
    "rapport_2026-02_nantes.csv": (
        "jour;ca_ht\n"
        "lundi;1290.00\n"
        "mardi;1850.00\n"
        "mercredi;2140.00\n"
        "jeudi;960.00\n"
        "vendredi;2750.00\n"
    ),
    "note_reunion_03.txt": "Penser a verifier les bornes de recharge a Marseille.\n",
    "brouillon_test.tmp": "test temporaire a supprimer\n",
    "export_vieux.tmp": "ancien export obsolete\n",
    "sauvegarde_caisse.bak": "BACKUP_CAISSE_2026_01_OK\n",
}


AGENCES_VENTES = {
    "bordeaux": {
        "ventes_2026-01.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-01-05;BDX-001;VAE-URB-01;2;1450.00;PAYE
2026-01-09;BDX-002;ACC-CAS-01;5;65.00;PAYE
2026-01-14;BDX-003;VAE-VTC-02;2;1890.00;paye
2026-01-19;BDX-004;VEL-VIL-01;3;520.00;PAYE
2026-01-24;BDX-005;VAE-CARGO-01;1;2850.00;ANNULE
2026-01-28;BDX-006;BAT-500-01;2;490.00;PAYE
""",
        "ventes_2026-02.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-02-03;BDX-007;VAE-CARGO-01;1;2850.00;PAYE
2026-02-08;BDX-008;VAE-PLI-01;2;1290.00;PAYE
2026-02-12;BDX-009;ACC-ANT-02;N/A;79.00;PAYE
2026-02-18;BDX-010;VEL-GRA-02;2;980.00; Paye 
2026-02-25;BDX-011;ACC-SAC-03;4;55.00;PAYE
""",
        "ventes_2026-03.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-03-04;BDX-012;VAE-VTC-02;3;1890.00;PAYE
2026-03-10;BDX-013;VAE-URB-01;2;1450.00;PAYE
2026-03-16;BDX-014;BAT-CHG-02;3;95.00;PAYE
2026-03-21;BDX-015;VAE-PLI-01;2;1290.00;Annule
2026-03-27;BDX-016;VEL-VIL-01;4;520.00;PAYE
""",
    },
    "lille": {
        "ventes_2026-01.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-01-06;LIL-001;VAE-URB-01;2;1450.00;PAYE
2026-01-11;LIL-002;VEL-VIL-01;4;520.00;PAYE
2026-01-15;LIL-003;ACC-ANT-02;6;??;PAYE
2026-01-21;LIL-004;VAE-PLI-01;2;1290.00;paye
2026-01-29;LIL-005;ACC-CAS-01;4;65.00;PAYE
""",
        "ventes_2026-02.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-02-04;LIL-006;VAE-VTC-02;2;1890.00;PAYE
2026-02-11;LIL-007;BAT-500-01;3;490.00;PAYE
2026-02-17;LIL-008;VEL-GRA-02;1;980.00;ANNULE
2026-02-23;LIL-009;VAE-URB-01;2;1450.00;PAYE
""",
        "ventes_2026-03.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-03-03;LIL-010;VAE-CARGO-01;1;2850.00;PAYE
2026-03-09;LIL-011;VAE-PLI-01;2;1290.00;PAYE
2026-03-18;LIL-012;ACC-SAC-03;5;55.00;PAYE
2026-03-26;LIL-013;BAT-CHG-02;4;95.00;PAYE
""",
    },
    "lyon": {
        "ventes_2026-01.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-01-04;LYO-001;VAE-CARGO-01;2;2850.00;PAYE
2026-01-08;LYO-002;VAE-URB-01;3;1450.00;PAYE
2026-01-13;LYO-003;ACC-CAS-01;8;65.00;paye
2026-01-19;LYO-004;VAE-VTC-02;2;1890.00;PAYE
2026-01-25;LYO-005;BAT-500-01;3;490.00;PAYE
""",
        "ventes_2026-02.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-02-02;LYO-006;VAE-URB-01;4;1450.00;PAYE
2026-02-07;LYO-007;VAE-PLI-01;3;1290.00;PAYE
2026-02-14;LYO-008;VEL-GRA-02;2;980.00;PAYE
2026-02-20;LYO-009;ACC-ANT-02;6;79.00;PAYE
2026-02-26;LYO-010;VAE-VTC-02;1;1890.00;ANNULE
""",
        "ventes_2026-03.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-03-02;LYO-011;VAE-CARGO-01;2;2850.00;PAYE
2026-03-08;LYO-012;VAE-VTC-02;3;1890.00;PAYE
2026-03-12;LYO-013;ACC-CAS-01;-2;65.00;PAYE
2026-03-19;LYO-014;VEL-VIL-01;3;520.00; Paye 
2026-03-23;LYO-015;BAT-CHG-02;2;erreur;PAYE
2026-03-28;LYO-016;VAE-URB-01;2;1450.00;PAYE
""",
    },
    "marseille": {
        "ventes_2026-01.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-01-07;MRS-001;VAE-URB-01;2;1450.00;PAYE
2026-01-12;MRS-002;VEL-VIL-01;3;520.00;PAYE
2026-01-18;MRS-003;ACC-CAS-01;6;65.00;PAYE
2026-01-27;MRS-004;VAE-VTC-02;1;1890.00;PAYE
""",
        "ventes_2026-02.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-02-05;MRS-005;VAE-PLI-01;2;1290.00;PAYE
2026-02-11;MRS-006;ACC-ANT-02;0;79.00;PAYE
2026-02-16;MRS-007;BAT-500-01;2;490.00;paye
2026-02-22;MRS-008;VAE-CARGO-01;1;2850.00;Annule
""",
        "ventes_2026-03.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-03-05;MRS-009;VAE-CARGO-01;1;2850.00;PAYE
2026-03-13;MRS-010;VAE-URB-01;2;1450.00;PAYE
2026-03-20;MRS-011;VEL-GRA-02;2;980.00;PAYE
2026-03-29;MRS-012;ACC-SAC-03;4;55.00;PAYE
""",
    },
    "nantes": {
        "ventes_2026-01.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-01-05;NTE-001;VAE-URB-01;3;1450.00;PAYE
2026-01-10;NTE-002;VAE-PLI-01;2;1290.00;PAYE
2026-01-17;NTE-003;ACC-ANT-02;5;79.00;PAYE
2026-01-24;NTE-004;VEL-VIL-01;2;520.00;paye
""",
        "ventes_2026-02.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-02-06;NTE-005;VAE-CARGO-01;2;2850.00;PAYE
2026-02-13;NTE-006;VAE-VTC-02;2;1890.00;PAYE
2026-02-19;NTE-007;BAT-500-01;2;490.00;PAYE
2026-02-27;NTE-008;ACC-CAS-01;6;65.00;ANNULE
""",
        "ventes_2026-03.csv": """\
date;commande_id;sku;quantite;prix_unitaire_ht;statut
2026-03-04;NTE-009;VAE-URB-01;3;1450.00;PAYE
2026-03-11;NTE-010;VEL-GRA-02;2;980.00;PAYE
2026-03-15;NTE-011;BAT-CHG-02;1;-50.00;PAYE
2026-03-22;NTE-012;VAE-PLI-01;2;1290.00;PAYE
2026-03-30;NTE-013;ACC-SAC-03;6;55.00;PAYE
""",
    },
}


# 26 lignes -> 23 commandes uniques (3 doublons : CMD-2026-004, CMD-2026-011, CMD-2026-019)
EXPEDITIONS_T1 = """\
CMD-2026-001
CMD-2026-002
CMD-2026-003
CMD-2026-004
CMD-2026-004
CMD-2026-005
CMD-2026-006
CMD-2026-007
CMD-2026-008
CMD-2026-009
CMD-2026-010
CMD-2026-011
CMD-2026-011
CMD-2026-012
CMD-2026-013
CMD-2026-014
CMD-2026-015
CMD-2026-016
CMD-2026-017
CMD-2026-018
CMD-2026-019
CMD-2026-019
CMD-2026-020
CMD-2026-021
CMD-2026-022
CMD-2026-023
"""

# 22 commandes uniques :
# - 19 communes avec expeditions_t1
# - 4 expediees mais non facturees : CMD-2026-007, CMD-2026-014, CMD-2026-021, CMD-2026-023
# - 3 facturees mais non expediees : CMD-2026-024, CMD-2026-025, CMD-2026-026
FACTURES_T1 = """\
CMD-2026-001
CMD-2026-002
CMD-2026-003
CMD-2026-004
CMD-2026-005
CMD-2026-006
CMD-2026-008
CMD-2026-009
CMD-2026-010
CMD-2026-011
CMD-2026-012
CMD-2026-013
CMD-2026-015
CMD-2026-016
CMD-2026-017
CMD-2026-018
CMD-2026-019
CMD-2026-020
CMD-2026-022
CMD-2026-024
CMD-2026-025
CMD-2026-026
"""

SKU_LYON = """\
VAE-CARGO-01
VAE-URB-01
ACC-CAS-01
VAE-VTC-02
BAT-500-01
VAE-PLI-01
VEL-GRA-02
ACC-ANT-02
VEL-VIL-01
"""

SKU_BORDEAUX = """\
VAE-URB-01
ACC-CAS-01
VAE-VTC-02
VEL-VIL-01
BAT-500-01
VAE-CARGO-01
VAE-PLI-01
VEL-GRA-02
ACC-SAC-03
BAT-CHG-02
"""


LOGS_BORNES = {
    "2026-01/bornes_lille.log": """\
2026-01-05 08:00:12 | LILLE | INFO | Borne L01 demarree
2026-01-09 11:24:05 | LILLE | WARNING | Tension instable sur prise 2
2026-01-14 16:40:19 | LILLE | ERROR | Echec lecture badge RFID
2026-01-21 09:05:00 | LILLE | INFO | Synchronisation nocturne OK
""",
    "2026-01/bornes_lyon.log": """\
2026-01-04 07:55:00 | LYON | INFO | Borne Y01 demarree
2026-01-11 14:12:33 | LYON | ERROR | Surintensite chargeur emplacement 3
2026-01-18 17:02:41 | LYON | WARNING | Batterie interne faible
2026-01-27 18:19:10 | LYON | ERROR | Perte reseau 4G pendant 12 min
""",
    "2026-02/bornes_bordeaux.log": """\
2026-02-02 08:10:00 | BORDEAUX | INFO | Controle quotidien OK
2026-02-10 13:45:22 | BORDEAUX | WARNING | Temperature boitier elevee
2026-02-19 15:30:11 | BORDEAUX | INFO | Mise a jour firmware terminee
""",
    "2026-02/bornes_marseille.log": """\
2026-02-03 08:01:44 | MARSEILLE | INFO | Borne M02 demarree
2026-02-08 10:17:09 | MARSEILLE | ERROR | Connecteur verrouille sur emplacement 1
2026-02-14 19:22:50 | MARSEILLE | CRITICAL | Coupure alimentation generale station M02
2026-02-15 09:00:02 | MARSEILLE | INFO | Redemarrage apres intervention
2026-02-24 16:48:12 | MARSEILLE | ERROR | Capteur de presence HS
""",
    "2026-03/bornes_lyon.log": """\
2026-03-03 08:05:10 | LYON | INFO | Borne Y02 demarree
2026-03-10 12:34:55 | LYON | WARNING | Temps de reponse serveur lent
2026-03-17 17:51:03 | LYON | CRITICAL | Surchauffe armoire electrique station Y02
2026-03-25 11:10:28 | LYON | ERROR | Echec deverrouillage emplacement 4
""",
    "2026-03/bornes_nantes.log": """\
2026-03-04 08:00:05 | NANTES | INFO | Borne N01 demarree
2026-03-12 14:22:18 | NANTES | WARNING | Badge technicien expire
2026-03-28 18:04:00 | NANTES | INFO | Controle fin de mois OK
""",
}


SAV_ZIP_CONTENU = {
    "manifeste.txt": (
        "PRESTATAIRE : Atelier SavCycle France\n"
        "PERIODE : T1 2026 (2026-01 a 2026-03)\n"
        "FICHIERS : 3 exports mensuels CSV (separateur point-virgule)\n"
        "REMARQUE : Fevrier ne comporte aucun retour clos.\n"
    ),
    "retours_2026-01.csv": """\
ticket_id;date;agence;sku;motif;cout_reparation_ht
SAV-001;2026-01-12;lyon;VAE-URB-01;Batterie;120.00
SAV-002;2026-01-16;bordeaux;VAE-VTC-02;Freins;65.00
SAV-003;2026-01-20;lille;VAE-PLI-01;Batterie;135.00
SAV-004;2026-01-26;marseille;VEL-VIL-01;Derailleur;45.00
SAV-005;2026-01-30;nantes;VAE-URB-01;Freins;55.00
""",
    "retours_2026-02.csv": """\
ticket_id;date;agence;sku;motif;cout_reparation_ht
""",
    "retours_2026-03.csv": """\
ticket_id;date;agence;sku;motif;cout_reparation_ht
SAV-006;2026-03-04;lyon;VAE-CARGO-01;Batterie;180.00
SAV-007;2026-03-09;marseille;VAE-URB-01;Moteur;210.00
SAV-008;2026-03-14;bordeaux;BAT-500-01;Batterie;INCONNU
SAV-009;2026-03-19;lille;VAE-VTC-02;Freins;70.00
SAV-010;2026-03-27;lyon;VAE-URB-01;Moteur;195.00
""",
}


def ecrire_texte(chemin: Path, contenu: str) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(contenu, encoding="utf-8", newline="\n")


def reinitialiser() -> None:
    if BASE_DIR.exists():
        shutil.rmtree(BASE_DIR)

    BASE_DIR.mkdir(parents=True, exist_ok=True)

    # Note de contexte
    ecrire_texte(BASE_DIR / "README_ENTREPRISE.txt", README_ENTREPRISE)

    # Référentiel
    ecrire_texte(BASE_DIR / "referentiel" / "catalogue.csv", CATALOGUE_CSV)
    ecrire_texte(BASE_DIR / "referentiel" / "agences.txt", AGENCES_TXT)

    # Dépôt en vrac
    for nom_fichier, contenu in VRAC_FICHIERS.items():
        ecrire_texte(BASE_DIR / "vrac_depot" / nom_fichier, contenu)

    # Ventes par agence et par mois
    for agence, fichiers in AGENCES_VENTES.items():
        for nom_fichier, contenu in fichiers.items():
            ecrire_texte(BASE_DIR / "agences" / agence / nom_fichier, contenu)

    # Logistique
    ecrire_texte(BASE_DIR / "logistique" / "expeditions_t1.txt", EXPEDITIONS_T1)
    ecrire_texte(BASE_DIR / "logistique" / "factures_t1.txt", FACTURES_T1)
    ecrire_texte(BASE_DIR / "logistique" / "sku_lyon.txt", SKU_LYON)
    ecrire_texte(BASE_DIR / "logistique" / "sku_bordeaux.txt", SKU_BORDEAUX)

    # Journaux de bornes de recharge
    for chemin_relatif, contenu in LOGS_BORNES.items():
        ecrire_texte(BASE_DIR / "logs_bornes" / chemin_relatif, contenu)

    # Archive ZIP des retours SAV
    zip_path = BASE_DIR / "imports" / "retours_sav_t1_2026.zip"
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for nom_interne, contenu in SAV_ZIP_CONTENU.items():
            info = zipfile.ZipInfo(nom_interne, date_time=(2026, 4, 2, 9, 30, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, contenu.encode("utf-8"))

    # Dossier exports prêt à l'emploi
    exports_dir = BASE_DIR / "exports"
    exports_dir.mkdir(parents=True, exist_ok=True)
    (exports_dir / ".gitkeep").write_text("", encoding="utf-8")


if __name__ == "__main__":
    reinitialiser()
    nb_fichiers = sum(1 for p in BASE_DIR.rglob("*") if p.is_file())
    print(f"Dossier régénéré : {BASE_DIR} ({nb_fichiers} fichiers)")
