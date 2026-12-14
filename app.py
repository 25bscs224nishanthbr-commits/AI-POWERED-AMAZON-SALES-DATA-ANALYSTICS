import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Amazon Sales Lens 3D",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

html_path = Path(__file__).parent / "index.html"
html_content = html_path.read_text(encoding="utf-8")

# The original website is a self-contained HTML page with its charts and 3D
# visualizations loaded from public CDN libraries.
components.html(
    html_content,
    height=14000,
    scrolling=True,
)
