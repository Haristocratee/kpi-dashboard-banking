-- ============================================================
-- REQUÊTES KPI PRINCIPALES — TABLEAU DE BORD BANCAIRE
-- Auteur : Harry TEGUE
-- ============================================================

-- ─── 1. PNB mensuel par agence ─────────────────────────────
SELECT
    annee,
    mois,
    agence,
    pnb,
    SUM(pnb) OVER (PARTITION BY agence ORDER BY annee, mois) AS pnb_cumule,
    pnb - LAG(pnb) OVER (PARTITION BY agence ORDER BY annee, mois) AS variation_mois,
    ROUND(100.0 * (pnb - LAG(pnb) OVER (PARTITION BY agence ORDER BY annee, mois))
          / NULLIF(LAG(pnb) OVER (PARTITION BY agence ORDER BY annee, mois), 0), 2) AS variation_pct
FROM kpis_mensuels
ORDER BY annee, mois, agence;


-- ─── 2. Taux d'attrition mensuel ──────────────────────────
SELECT
    annee,
    mois,
    agence,
    clients_churned,
    total_clients,
    ROUND(100.0 * clients_churned / NULLIF(total_clients, 0), 2) AS taux_attrition_pct,
    AVG(ROUND(100.0 * clients_churned / NULLIF(total_clients, 0), 2))
        OVER (PARTITION BY agence ORDER BY annee, mois ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
        AS attrition_moy_3mois
FROM kpis_mensuels
ORDER BY annee, mois, agence;


-- ─── 3. Taux d'acquisition nouveaux clients ────────────────
SELECT
    annee,
    mois,
    agence,
    nouveaux_clients,
    SUM(nouveaux_clients) OVER (PARTITION BY agence, annee ORDER BY mois) AS cumul_annee,
    ROUND(100.0 * nouveaux_clients / NULLIF(total_clients, 0), 2) AS taux_acquisition_pct
FROM kpis_mensuels
ORDER BY annee, mois, agence;


-- ─── 4. Top produits par volume de transactions ────────────
SELECT
    type_produit,
    COUNT(*) AS nb_transactions,
    SUM(montant) AS volume_total,
    AVG(montant) AS montant_moyen,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS part_volume_pct
FROM transactions
GROUP BY type_produit
ORDER BY volume_total DESC;


-- ─── 5. Performance agences — Ranking ─────────────────────
WITH agence_stats AS (
    SELECT
        agence,
        SUM(pnb) AS pnb_annuel,
        AVG(ROUND(100.0 * clients_churned / NULLIF(total_clients,0), 2)) AS attrition_moy,
        SUM(nouveaux_clients) AS total_acquisitions
    FROM kpis_mensuels
    WHERE annee = 2024
    GROUP BY agence
)
SELECT
    agence,
    pnb_annuel,
    RANK() OVER (ORDER BY pnb_annuel DESC) AS rang_pnb,
    attrition_moy,
    RANK() OVER (ORDER BY attrition_moy ASC) AS rang_retention,
    total_acquisitions
FROM agence_stats
ORDER BY pnb_annuel DESC;
