import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sqlite3
from pathlib import Path

st.set_page_config(page_title="KPI Dashboard Banking", page_icon="🏦",
                   layout="wide", initial_sidebar_state="expanded")

# ─── Connexion DB ─────────────────────────────────────────────────────────────
@st.cache_resource
def get_conn():
    if not Path('data/banking.db').exists():
        st.error("Base de données non trouvée. Lance d'abord : python data/generate_sample_data.py")
        st.stop()
    return sqlite3.connect('data/banking.db', check_same_thread=False)

conn = get_conn()

@st.cache_data(ttl=60)
def query(sql):
    return pd.read_sql(sql, conn)

# ─── Sidebar ──────────────────────────────────────────────────────────────────
st.sidebar.image("https://img.shields.io/badge/Banking_KPI-Dashboard-blue", use_column_width=True)
st.sidebar.markdown("## Filtres")

agences = query("SELECT DISTINCT agence FROM kpis_mensuels ORDER BY agence")['agence'].tolist()
agence_sel = st.sidebar.multiselect("Agences", agences, default=agences)
annee_sel = st.sidebar.selectbox("Année", [2024, 2023])

if not agence_sel:
    st.warning("Sélectionne au moins une agence.")
    st.stop()

agences_str = "','".join(agence_sel)

# ─── En-tête ──────────────────────────────────────────────────────────────────
st.markdown("# 🏦 KPI Dashboard Banking")
st.markdown(f"*Année {annee_sel} — {len(agence_sel)} agence(s) sélectionnée(s)*")
st.divider()

# ─── KPI Cards ────────────────────────────────────────────────────────────────
kpi_df = query(f'''
    SELECT SUM(pnb) as pnb, SUM(nouveaux_clients) as acq,
           SUM(clients_churned) as churn, AVG(total_clients) as clients
    FROM kpis_mensuels
    WHERE annee={annee_sel} AND agence IN ('{agences_str}')
''')

col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 PNB Annuel", f"{kpi_df['pnb'].iloc[0]/1e6:.1f} M€")
col2.metric("👥 Nouveaux Clients", f"{int(kpi_df['acq'].iloc[0]):,}")
col3.metric("📉 Clients Perdus", f"{int(kpi_df['churn'].iloc[0]):,}")
col4.metric("🏷️ Taux Attrition",
            f"{100*kpi_df['churn'].iloc[0]/max(kpi_df['clients'].iloc[0],1):.1f}%")

st.divider()

# ─── Graphiques ───────────────────────────────────────────────────────────────
col_left, col_right = st.columns(2)

with col_left:
    st.markdown("### 📈 Évolution mensuelle du PNB")
    pnb_df = query(f'''
        SELECT mois, agence, pnb FROM kpis_mensuels
        WHERE annee={annee_sel} AND agence IN ('{agences_str}')
        ORDER BY mois
    ''')
    fig = px.line(pnb_df, x='mois', y='pnb', color='agence',
                  markers=True, color_discrete_sequence=px.colors.qualitative.Set2)
    fig.update_layout(xaxis_title="Mois", yaxis_title="PNB (€)",
                      legend_title="Agence", height=350)
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    st.markdown("### 🏆 Classement des agences par PNB")
    rank_df = query(f'''
        SELECT agence, SUM(pnb) as pnb_total
        FROM kpis_mensuels
        WHERE annee={annee_sel} AND agence IN ('{agences_str}')
        GROUP BY agence ORDER BY pnb_total DESC
    ''')
    fig2 = px.bar(rank_df, x='pnb_total', y='agence', orientation='h',
                  color='pnb_total', color_continuous_scale='Blues',
                  text_auto='.2s')
    fig2.update_layout(yaxis={'categoryorder': 'total ascending'},
                       xaxis_title="PNB annuel (€)", yaxis_title="",
                       coloraxis_showscale=False, height=350)
    st.plotly_chart(fig2, use_container_width=True)

# ─── Table détaillée ──────────────────────────────────────────────────────────
st.markdown("### 📋 Données détaillées")
detail_df = query(f'''
    SELECT mois, agence, pnb,
           ROUND(100.0*clients_churned/total_clients, 2) as attrition_pct,
           nouveaux_clients, encours_depot+encours_credit as encours_total
    FROM kpis_mensuels
    WHERE annee={annee_sel} AND agence IN ('{agences_str}')
    ORDER BY mois, agence
''')
st.dataframe(detail_df.style.format({'pnb': '{:,.0f}', 'attrition_pct': '{:.1f}%',
                                     'encours_total': '{:,.0f}'}),
             use_container_width=True)

csv = detail_df.to_csv(index=False)
st.download_button("⬇️ Exporter CSV", csv, "kpi_banking.csv", "text/csv")

st.caption("📊 Harry TEGUE — Data Analyst | harrytegue@gmail.com")
