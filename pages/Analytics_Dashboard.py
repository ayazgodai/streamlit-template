
import streamlit as st
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils import add_footer, add_navigation

st.set_page_config(
    page_title="Analytics Dashboard", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add consistent navigation
add_navigation()

st.title("Analytics Dashboard")
st.write("Interactive visualizations appear here.")

add_footer()
