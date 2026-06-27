"""
Génère une base de données SQLite de démonstration pour le dashboard bancaire.
Usage : python data/generate_sample_data.py
"""
import sqlite3, numpy as np, pandas as pd
from datetime import date, timedelta
from pathlib import Path

np.random.seed(42)
Path('data').mkdir(exist_ok=True)
conn = sqlite3.connect('data/banking.db')
cur = conn.cursor()

AGENCES = ['Paris-Centre', 'Paris-Est', 'Boulogne', 'Saint-Denis', 'Créteil']
SEGMENTS = ['Particulier', 'PME', 'Corporate']

# Clients
clients = []
for i in range(1, 2001):
    entree = date(2020, 1, 1) + timedelta(days=np.random.randint(0, 1200))
    churned = np.random.random() < 0.12
    sortie = entree + timedelta(days=np.random.randint(180, 900)) if churned else None
    clients.append((i, np.random.choice(SEGMENTS, p=[0.7,0.2,0.1]),
                    np.random.choice(AGENCES), str(entree),
                    str(sortie) if sortie else None,
                    'Churned' if churned else 'Actif'))

cur.execute('''CREATE TABLE IF NOT EXISTS clients
               (client_id INTEGER PRIMARY KEY, segment TEXT, agence TEXT,
                date_entree TEXT, date_sortie TEXT, statut TEXT)''')
cur.executemany('INSERT OR REPLACE INTO clients VALUES (?,?,?,?,?,?)', clients)

# Transactions
cur.execute('''CREATE TABLE IF NOT EXISTS transactions
               (transaction_id INTEGER PRIMARY KEY, client_id INTEGER,
                date_transaction TEXT, type_produit TEXT, montant REAL,
                agence TEXT, mois INTEGER, annee INTEGER)''')
TYPES = ['Dépôt', 'Crédit', 'Virement', 'Carte']
TYPE_P = [0.35, 0.25, 0.25, 0.15]
txns = []
for i in range(1, 50001):
    d = date(2023, 1, 1) + timedelta(days=np.random.randint(0, 730))
    montant = np.random.lognormal(8, 1.5)
    txns.append((i, np.random.randint(1, 2001), str(d),
                 np.random.choice(TYPES, p=TYPE_P), round(montant, 2),
                 np.random.choice(AGENCES), d.month, d.year))
cur.executemany('INSERT OR REPLACE INTO transactions VALUES (?,?,?,?,?,?,?,?)', txns)

# KPIs mensuels
cur.execute('''CREATE TABLE IF NOT EXISTS kpis_mensuels
               (mois INTEGER, annee INTEGER, agence TEXT, pnb REAL,
                nouveaux_clients INTEGER, clients_churned INTEGER,
                total_clients INTEGER, encours_depot REAL, encours_credit REAL,
                PRIMARY KEY (mois, annee, agence))''')
kpis = []
for annee in [2023, 2024]:
    for mois in range(1, 13):
        for agence in AGENCES:
            pnb_base = {'Paris-Centre': 850000, 'Paris-Est': 620000,
                        'Boulogne': 750000, 'Saint-Denis': 480000, 'Créteil': 550000}[agence]
            saisonnalite = 1 + 0.15 * np.sin(2 * np.pi * mois / 12)
            kpis.append((mois, annee, agence,
                         round(pnb_base * saisonnalite * np.random.uniform(0.92, 1.08), 2),
                         int(np.random.poisson(25)), int(np.random.poisson(8)),
                         int(np.random.uniform(350, 450)),
                         round(np.random.uniform(15e6, 25e6), 2),
                         round(np.random.uniform(8e6, 18e6), 2)))
cur.executemany('INSERT OR REPLACE INTO kpis_mensuels VALUES (?,?,?,?,?,?,?,?,?)', kpis)

conn.commit()
conn.close()
print(f'✅ Base créée : data/banking.db')
print(f'   - {len(clients)} clients')
print(f'   - {len(txns)} transactions')
print(f'   - {len(kpis)} entrées KPI')
