import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(layout="wide", initial_sidebar_state="collapsed")

# Menghilangkan padding & header bawaan Streamlit agar mirip web asli
st.markdown(
    """
    <style>
        .block-container { padding: 0rem; max-width: 100%; }
        header { visibility: hidden; }
        footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

# Sesuaikan height (dalam piksel) dengan tinggi halaman web Anda
components.html(html_code, height=900, scrolling=True)
