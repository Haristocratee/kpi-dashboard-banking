-- ============================================================
-- RAPPORT MENSUEL AUTOMATISÉ — À EXÉCUTER EN FIN DE MOIS
-- Auteur : Harry TEGUE
-- ============================================================

-- Paramètre : définir le mois et l'année cibles
-- Remplacer :mois et :annee par les valeurs souhaitées

WITH periode AS (
    SELECT 12 AS mois_cible, 2024 AS annee_cible
),
current_period AS (
    SELECT k.*, p.mois_cible, p.annee_cible
    FROM kpis_mensuels k, periode p
    WHERE k.mois = p.mois_cible AND k.annee = p.annee_cible
),
prev_period AS (
    SELECT k.*
    FROM kpis_mensuels k, periode p
    WHERE k.mois = p.mois_cible - 1 AND k.annee = p.annee_cible
)
SELECT
    c.agence,
    c.pnb AS pnb_mois,
    p.pnb AS pnb_mois_precedent,
    ROUND(100.0 * (c.pnb - p.pnb) / NULLIF(p.pnb, 0), 1) AS evolution_pnb_pct,
    c.nouveaux_clients,
    c.clients_churned,
    c.total_clients,
    ROUND(100.0 * c.clients_churned / NULLIF(c.total_clients, 0), 2) AS taux_attrition,
    c.encours_depot + c.encours_credit AS encours_total
FROM current_period c
LEFT JOIN prev_period p ON c.agence = p.agence
ORDER BY c.pnb DESC;
