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
