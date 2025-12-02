import streamlit as st
import pandas as pd

url = ("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/taxis.csv")
df = pd.read_csv(url)

st.title("Bienvenue sur le site d'Abou")

ville = st.selectbox("Indiquer votre arrondissemnt de récupération :", ["Manhattan", "Bronx", "Queens", "nan"])
images = {
    "Manhattan": "manhattan.jfif",
    "Bronx": "Bronx.jpeg",
    "Queens": "Queens.jpeg",
    "nan": "NAN.jfif"
}
st.write(" Tu as choisi: ", ville
         )
st.image(images[ville])



