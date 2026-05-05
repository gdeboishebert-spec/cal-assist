# CALL ASSIST — Pilotage financier startup

**Auteur** : [Votre nom]
**Cours** : Startup Business Plan & Financial Steering — B1 S2
**Date** : Mai 2026
**Concept** : SaaS d'IA vocale pour réservations & commandes restaurants (à partir de 89€/mois)

---

## 📦 Contenu du dossier

| Fichier | Description |
|---|---|
| `Call_Assist_PL_Dashboard.xlsx` | Modèle financier complet (9 onglets) |
| `Dashboard.html` | Dashboard interactif web (à ouvrir dans un navigateur) |
| `Dashboard_standalone.html` | Version 100% offline du dashboard (un seul fichier) |
| `Apercu.html` | Note de synthèse + lien de téléchargement |
| `README.md` | Ce document |

---

## 🎯 Livrables demandés (séances 7 & 8)

### 1. Plan financier 3 ans
- ✅ Compte de résultat mensuel Y1 (Avr 26 → Mar 27)
- ✅ Compte de résultat annuel Y1 / Y2 / Y3
- ✅ Hypothèses centralisées et modifiables
- ✅ KPIs : CAC, CLV, ratio CLV/CAC, churn, ARPU

### 2. Dashboard de pilotage
- ✅ Comparaison Budget vs Actual mensuel
- ✅ Feux tricolores (VERT ≥ Budget · ORANGE entre -2,5% et 0% · ROUGE < -2,5%)
- ✅ Décomposition de la variance **Volume / Prix / Mix** (méthodologie séance 7)
- ✅ Suivi cash & runway avec alerte conditionnelle
- ✅ Recommandations managériales

---

## 🧮 Hypothèses retenues (prudentes)

| Variable | Valeur | Justification |
|---|---|---|
| Lancement commercial | M4 (juillet 2026) | 3 mois de build produit |
| Cofondateurs | 2, salaire 0€ Y1 | Bootstrapping |
| Apport initial | 42 000 € | Apport perso + Bpifrance |
| Tarifs | Solo 99€ · Pro 199€ · Multi 399€ | Positionnement marché |
| Mix cible | 65% Solo · 30% Pro · 5% Multi | PME indépendantes majoritaires |
| Churn mensuel | 5% | Standard SaaS B2B early-stage |
| CAC | 180 € | Mix terrain + digital |
| Marge brute | ~78% | Coûts API IA + hébergement |
| IS | 15% jusqu'à 42,5k€ puis 25% | Régime PME français |

---

## 📊 Onglets du fichier Excel

1. **Couverture** — sommaire & mode d'emploi
2. **Hypothèses** — toutes les variables modifiables (cellules bleues)
3. **P&L Y1 mensuel** — compte de résultat mois par mois avec logique churn/new clients
4. **P&L 3 ans** — synthèse Y1/Y2/Y3 + KPIs
5. **Budget mensuel** — référence pour le pilotage, par segment
6. **Actual mensuel** — réalisé Y1 (M1-M6 simulés à des fins de démo, M7-M12 vides)
7. **Variance** — décomposition Volume / Prix / Mix
8. **Dashboard** — feux tricolores + KPIs + recommandations
9. **Cash & Runway** — burn rate avec alerte runway < 6 mois

---

## 💡 Mode d'emploi

1. Ouvrir `Call_Assist_PL_Dashboard.xlsx` dans Excel ou Google Sheets
2. Modifier les **cellules bleues** dans l'onglet *Hypothèses* — tout se recalcule
3. Remplacer les valeurs *Actual* M1-M6 par les vrais chiffres au fil des mois
4. Remplir M7-M12 au fur et à mesure
5. Le Dashboard et la page Variance se mettent à jour automatiquement

Pour le dashboard interactif : ouvrir `Dashboard_standalone.html` dans un navigateur (fonctionne offline).

---

## 📐 Méthodologie

- **Variance Volume** : (Volume Actual − Volume Budget) × Prix Budget
- **Variance Prix** : (Prix Actual − Prix Budget) × Volume Actual
- **Variance Mix** : effet de la variation de la composition du portefeuille à volume total constant
- **Seuil d'alerte** : ±2,5% (séance 7)
- **Runway** : Cash actuel / Burn mensuel moyen (3 derniers mois)

---

*Modèle construit selon les principes du cours de M. Pierre-François Jeandet.*
