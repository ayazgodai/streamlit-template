
import streamlit as st
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils import add_footer, add_navigation

st.set_page_config(
    page_title="Settings", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add consistent navigation
add_navigation()

st.title("Settings")
st.write("Configure platform preferences here.")

add_footer()
