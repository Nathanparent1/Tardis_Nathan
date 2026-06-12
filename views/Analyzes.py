import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

@st.cache_data
def load_data():
    return pd.read_csv("cleaned_dataset.csv")

df = load_data()


st.header("Distribution des retards")

target_col = "Average delay of late trains at arrival"

fig, ax = plt.subplots(figsize=(10, 4))
sns.histplot(df[target_col], bins=50, kde=True, ax=ax, color="#0055A5")
ax.set_title("Répartition de la durée des retards à l'arrivée (en minutes)")
ax.set_xlabel("Retard (minutes)")
ax.set_ylabel("Nombre de trains")

st.pyplot(fig)
