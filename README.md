# 🏦 KPI Dashboard Banking — Suivi Analytique des Performances

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat&logo=postgresql&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat&logo=plotly&logoColor=white)

> Pipeline analytique complet : de la base de données SQL à un dashboard interactif pour le suivi des KPIs commerciaux d'une banque.

---


## Visualisation

![Évolution mensuelle du PNB · Classement agences · Répartition par produit · KPI](assets/viz_2_banking.png)

> *Évolution mensuelle du PNB · Classement agences · Répartition par produit · KPI*
## 🎯 Contexte métier

Ce projet simule l'environnement analytique d'un Data Analyst en banque de détail — directement inspiré de mon stage chez **Afriland First Bank**. Il couvre le cycle complet : modélisation des données → requêtes SQL → visualisation décisionnelle.

---

## 📊 KPIs suivis

| KPI | Description |
|-----|-------------|
| **PNB mensuel** | Produit Net Bancaire par agence et par mois |
| **Taux d'acquisition** | Nouveaux clients / mois |
| **Taux d'attrition** | Clients perdus / total clients |
| **Encours moyen** | Dépôts + crédits par segment client |
| **ROE** | Return on Equity par ligne de produit |

---

## 🗂️ Structure

```
kpi-dashboard-banking/
├── sql/
│   ├── 01_schema.sql              # Création des tables
│   ├── 02_kpi_queries.sql         # Requêtes KPI principales
│   └── 03_reporting_mensuel.sql   # Rapport mensuel automatisé
├── data/
│   └── generate_sample_data.py    # Génération données de démonstration
├── app.py                         # Dashboard Streamlit
└── requirements.txt
```

---

## ⚙️ Lancement

```bash
pip install -r requirements.txt
python data/generate_sample_data.py   # Génère banking.db
streamlit run app.py
```

---

## 📸 Aperçu

Le dashboard présente :
- **4 cartes KPI** en temps réel (PNB, clients actifs, taux attrition, NPS)
- **Graphique d'évolution** mensuelle du PNB par agence
- **Heatmap** des transactions par jour/heure
- **Table détaillée** exportable en CSV

---

## 👤 Auteur

**Harry TEGUE** — Data Analyst | Paris
📧 harrytegue@gmail.com
