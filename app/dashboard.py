
import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# Ajouter le dossier principal du projet au chemin Python
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.data_loader import load_data


# Configuration de la page
st.set_page_config(
    page_title="Developer Insights Dashboard",
    page_icon="📊",
    layout="wide"
)


# Chargement des données avec cache
@st.cache_data(show_spinner="Chargement des données...")
def get_data():
    return load_data()


# Titre
st.title("📊 Developer Insights Dashboard")
st.markdown(
    "Analyse des données de Stack Overflow Developer Survey 2019."
)

# Charger le dataset
try:
    df = get_data()
except Exception as e:
    st.error(f"Erreur lors du chargement des données : {e}")
    st.stop()

if df.empty:
    st.warning("Le dataset ne contient aucune donnée.")
    st.stop()


# -------------------------
# FILTRES
# -------------------------
st.sidebar.header("Filtres")

filtered_df = df

if "Country" in df.columns:
    countries = sorted(df["Country"].dropna().astype(str).unique())
    selected_country = st.sidebar.selectbox(
        "Pays",
        ["Tous"] + countries
    )

    if selected_country != "Tous":
        filtered_df = filtered_df[
            filtered_df["Country"].astype(str) == selected_country
        ]

if "Gender" in df.columns:
    genders = sorted(df["Gender"].dropna().astype(str).unique())
    selected_gender = st.sidebar.selectbox(
        "Genre",
        ["Tous"] + genders
    )

    if selected_gender != "Tous":
        filtered_df = filtered_df[
            filtered_df["Gender"].astype(str) == selected_gender
        ]


# Vérifier les données après filtrage
if filtered_df.empty:
    st.warning("Aucune donnée disponible pour ces filtres.")
    st.stop()


# -------------------------
# INDICATEURS CLÉS (KPI)
# -------------------------
total_developers = len(filtered_df)

if "Age" in filtered_df.columns:
    ages = pd.to_numeric(filtered_df["Age"], errors="coerce").dropna()
    average_age = ages.mean() if not ages.empty else None
else:
    ages = pd.Series(dtype="float64")
    average_age = None

if "Country" in filtered_df.columns:
    total_countries = filtered_df["Country"].nunique()
else:
    total_countries = 0

col1, col2, col3 = st.columns(3)

col1.metric("👨‍💻 Nombre de répondants", f"{total_developers:,}")

col2.metric(
    "🎂 Âge moyen",
    f"{average_age:.1f} ans" if average_age is not None else "N/D"
)

col3.metric("🌍 Nombre de pays", f"{total_countries:,}")


st.divider()


# -------------------------
# DISTRIBUTION DES ÂGES
# -------------------------
st.subheader("🎂 Distribution des développeurs par âge")

if not ages.empty:
    age_data = pd.DataFrame({"Âge": ages})

    fig_age = px.histogram(
        age_data,
        x="Âge",
        nbins=20,
        title="Répartition des développeurs selon l'âge",
        labels={"count": "Nombre de développeurs"}
    )

    fig_age.update_layout(
        xaxis_title="Âge",
        yaxis_title="Nombre de développeurs"
    )

    st.plotly_chart(fig_age, use_container_width=True)
else:
    st.info("Aucune information sur l'âge disponible.")


# -------------------------
# DISTRIBUTION PAR GENRE
# -------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("👥 Répartition par genre")

    if "Gender" in filtered_df.columns:
        gender_counts = (
            filtered_df["Gender"]
            .dropna()
            .value_counts()
            .reset_index()
        )
        gender_counts.columns = ["Genre", "Nombre"]

        if not gender_counts.empty:
            fig_gender = px.pie(
                gender_counts,
                names="Genre",
                values="Nombre",
                hole=0.4,
                title="Répartition des genres"
            )
            st.plotly_chart(fig_gender, use_container_width=True)
        else:
            st.info("Aucune donnée sur le genre.")
    else:
        st.info("Colonne Gender indisponible.")


# -------------------------
# TOP 10 DES PAYS
# -------------------------
with col2:
    st.subheader("🌍 Top 10 des pays")

    if "Country" in filtered_df.columns:
        country_counts = (
            filtered_df["Country"]
            .dropna()
            .value_counts()
            .head(10)
            .rename_axis("Pays")
            .reset_index(name="Nombre")
        )

        if not country_counts.empty:
            fig_country = px.bar(
                country_counts.sort_values("Nombre"),
                x="Nombre",
                y="Pays",
                orientation="h",
                title="Les 10 pays les plus représentés"
            )
            st.plotly_chart(fig_country, use_container_width=True)
        else:
            st.info("Aucune donnée sur les pays.")
    else:
        st.info("Colonne Country indisponible.")


# -------------------------
# TYPES DE DÉVELOPPEURS
# -------------------------
st.subheader("💻 Types de développeurs")

if "DevType" in filtered_df.columns:
    dev_types = (
        filtered_df["DevType"]
        .dropna()
        .astype(str)
        .str.split(";")
        .explode()
        .str.strip()
    )

    dev_types = dev_types[dev_types != ""]

    dev_counts = (
        dev_types.value_counts()
        .head(10)
        .rename_axis("Type de développeur")
        .reset_index(name="Nombre")
    )

    if not dev_counts.empty:
        fig_dev = px.bar(
            dev_counts.sort_values("Nombre"),
            x="Nombre",
            y="Type de développeur",
            orientation="h",
            title="Top 10 des types de développeurs"
        )

        st.plotly_chart(fig_dev, use_container_width=True)
    else:
        st.info("Aucune donnée sur les types de développeurs.")
else:
    st.info("Colonne DevType indisponible.")


# Pied de page
st.divider()
st.caption("Projet Developer Insights | Stack Overflow Developer Survey 2019")
