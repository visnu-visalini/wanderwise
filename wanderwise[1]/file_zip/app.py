"""
WanderWise+ - AI-Powered Location-Based Smart Travel Guide
Main Streamlit Application
"""
import streamlit as st
import os
from typing import Optional
from loguru import logger

# Configure logging
logger.add("logs/wanderwise.log", rotation="1 day", retention="7 days")

# Import custom modules
from config import settings, Paths
from utils.auth import AuthManager
from utils.session import SessionManager
from components.sidebar import render_sidebar
from components.map_view import render_map
from components.chat_interface import render_chat
from components.itinerary import render_itinerary


def initialize_app():
    """Initialize the Streamlit app with configuration"""
    st.set_page_config(
        page_title="WanderWise+ 🌍",
        page_icon="🌍",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for travel theme
    st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 5px;
    }
    .travel-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    </style>
    """, unsafe_allow_html=True)


def check_api_keys():
    """Check if required API keys are configured"""
    if not settings.foursquare_api_key or settings.foursquare_api_key == "your_foursquare_api_key_here":
        st.error("🔑 Foursquare API key is required! Please configure it in your .env file.")
        st.info("Get your API key from: https://developer.foursquare.com/")
        return False
    return True


def main():
    """Main application function"""
    initialize_app()
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🌍 WanderWise+ - AI Travel Companion</h1>
        <p>Discover amazing places with AI-powered recommendations</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Check API configuration
    if not check_api_keys():
        st.stop()
    
    # Initialize session state
    if 'session_manager' not in st.session_state:
        st.session_state.session_manager = SessionManager()
    
    if 'auth_manager' not in st.session_state:
        st.session_state.auth_manager = AuthManager()
    
    # Authentication check
    if not st.session_state.auth_manager.is_authenticated():
        render_login_page()
        return
    
    # Main app layout
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Sidebar content
        render_sidebar()
        
        # Chat interface
        render_chat()
    
    with col2:
        # Map and itinerary tabs
        tab1, tab2 = st.tabs(["🗺️ Map View", "📋 Itinerary"])
        
        with tab1:
            render_map()
        
        with tab2:
            render_itinerary()


def render_login_page():
    """Render the login/registration page"""
    st.markdown("## 🔐 Welcome to WanderWise+")
    
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Login")
            
            if submit:
                if st.session_state.auth_manager.login(username, password):
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid credentials")
    
    with tab2:
        with st.form("register_form"):
            new_username = st.text_input("Choose Username")
            new_password = st.text_input("Choose Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")
            email = st.text_input("Email (optional)")
            submit = st.form_submit_button("Register")
            
            if submit:
                if new_password != confirm_password:
                    st.error("Passwords don't match")
                elif len(new_password) < 6:
                    st.error("Password must be at least 6 characters")
                elif st.session_state.auth_manager.register(new_username, new_password, email):
                    st.success("Registration successful! Please login.")
                else:
                    st.error("Username already exists")


if __name__ == "__main__":
    main()
