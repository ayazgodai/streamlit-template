
import streamlit as st
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils import add_footer, add_navigation

st.set_page_config(
    page_title="Data Upload", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add consistent navigation
add_navigation()

st.title("Data Upload")
st.write("Upload your CSV, Excel, or database files to begin analyzing.")

file = st.file_uploader("Upload File", type=["csv", "xlsx"])
if file:
    st.success("File uploaded successfully!")

add_footer()
