"""
Deployment version of WanderWise+ app
Optimized for cloud deployment
"""
import streamlit as st
import os
import sys

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set page config first
st.set_page_config(
    page_title="WanderWise+ 🌍",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import and run the main app
try:
    from app_minimal import main
    if __name__ == "__main__":
        main()
except ImportError as e:
    st.error(f"Import error: {e}")
    st.info("Please ensure all dependencies are installed correctly.")
except Exception as e:
    st.error(f"Application error: {e}")
    st.info("Please check the application logs for more details.")
