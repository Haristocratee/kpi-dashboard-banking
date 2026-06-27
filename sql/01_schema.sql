-- ============================================================
-- SCHÉMA BASE DE DONNÉES BANCAIRE
-- Auteur : Harry TEGUE
-- ============================================================

CREATE TABLE IF NOT EXISTS clients (
    client_id     INTEGER PRIMARY KEY,
    segment       VARCHAR(20),   -- 'Particulier', 'PME', 'Corporate'
    agence        VARCHAR(50),
    date_entree   DATE,
    date_sortie   DATE,          -- NULL si actif
    statut        VARCHAR(10)    -- 'Actif', 'Inactif', 'Churned'
);

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id  INTEGER PRIMARY KEY,
    client_id       INTEGER REFERENCES clients(client_id),
    date_transaction DATE,
    type_produit    VARCHAR(30),  -- 'Dépôt', 'Crédit', 'Virement', 'Carte'
    montant         DECIMAL(15,2),
    agence          VARCHAR(50),
    mois            INTEGER,
    annee           INTEGER
);

CREATE TABLE IF NOT EXISTS kpis_mensuels (
    mois            INTEGER,
    annee           INTEGER,
    agence          VARCHAR(50),
    pnb             DECIMAL(15,2),
    nouveaux_clients INTEGER,
    clients_churned  INTEGER,
    total_clients    INTEGER,
    encours_depot    DECIMAL(15,2),
    encours_credit   DECIMAL(15,2),
    PRIMARY KEY (mois, annee, agence)
);

-- Index performances
CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(date_transaction);
CREATE INDEX IF NOT EXISTS idx_transactions_client ON transactions(client_id);
CREATE INDEX IF NOT EXISTS idx_clients_agence ON clients(agence);
