# app.py

import streamlit as st
from cocktail_api import get_cocktail
import requests
import random

st.set_page_config(page_title="Cocktail Explorer", layout="centered")

st.title("🍸 Cocktail Explorer")

# -------------------------
# BARRE DE RECHERCHE
# -------------------------
query = st.text_input("Nom du cocktail")
lang = st.selectbox("Langue des instructions", ["en", "fr", "es", "de", "it"])
col1, col2 = st.columns(2)

# -------------------------
# BOUTON : recherche
# -------------------------
if col1.button("Chercher"):
    data = get_cocktail(query)
    if not data:
        st.error("Aucun cocktail trouvé 😢")
    else:
        st.image(data["image"], width=300)
        st.subheader(data["name"])
        st.caption(f"Verre : {data['glass']}")

        st.markdown("### Ingrédients")
        for ing in data["ingredients"]:
            st.write(f"- **{ing['ingredient']}** : {ing['measure']}")

        st.markdown("### Instructions")
        inst = data["instructions"].get(lang)
        st.write(inst or "Pas de traduction dispo pour cette langue.")

# -------------------------
# BOUTON : cocktail aléatoire
# -------------------------
if col2.button("Aléatoire"):
    random_list = ["margarita", "mojito", "martini", "gin tonic", "daiquiri"]
    name = random.choice(random_list)
    st.write(f"Cocktail choisi : {name}")
    data = get_cocktail(name)

    st.image(data["image"], width=300)
    st.subheader(data["name"])
    st.caption(f"Verre : {data['glass']}")

    st.markdown("### Ingrédients")
    for ing in data["ingredients"]:
        st.write(f"- **{ing['ingredient']}** : {ing['measure']}")

    st.markdown("### Instructions")
    inst = data["instructions"].get(lang)
    st.write(inst or "Pas de traduction dispo pour cette langue.")
