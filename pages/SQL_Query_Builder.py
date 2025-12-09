
import streamlit as st
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils import add_footer, add_navigation

st.set_page_config(
    page_title="SQL Query Builder", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add consistent navigation
add_navigation()

st.title("SQL Query Builder")
st.write("Create SQL queries using natural language with AI assistance.")

user_question = st.text_input("Ask a question about your data")
if user_question:
    st.info("AI will convert this to SQL...")

add_footer()
