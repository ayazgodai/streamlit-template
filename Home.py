
import streamlit as st
from utils import add_footer, add_navigation

st.set_page_config(
    page_title="Home", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add consistent navigation
add_navigation()

# Right Content
st.title("AI-Powered Data Analysis Platform")
st.subheader("Transform your spreadsheets into smart insights — effortlessly.")

st.write("""
Upload your data, explore patterns, ask questions in natural language, 
and generate SQL queries without writing code. This tool empowers teams to collaborate, 
analyze, and make data-driven decisions faster.
""")

st.header("How it Works")
st.write("Upload → Analyze → Ask Questions → Automate → Export")

add_footer()
