# app.py
import streamlit as st
import pandas as pd
from src.main import run as run_pipeline

st.title("YT Long-to-Shorts — MVP")
url = st.text_input("Pega la URL del video de YouTube")
top_k = st.slider("Cantidad de segmentos", 3, 15, 8)

if st.button("Analizar"):
    try:
        rows = run_pipeline(url, top_k=top_k)
        df = pd.DataFrame(rows)
        st.dataframe(df[["start_hhmmss","end_hhmmss","seconds","score","text"]])
        st.download_button("Descargar CSV", df.to_csv(index=False).encode("utf-8"), "segments.csv", "text/csv")
        st.download_button("Descargar JSON", pd.Series(rows).to_json().encode("utf-8"), "segments.json", "application/json")
    except Exception as e:
        st.error(f"Error: {e}")
