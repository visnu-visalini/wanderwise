"""
WanderWise+ - AI-Powered Location-Based Smart Travel Guide (Minimal Version)
Main Streamlit Application
"""
import streamlit as st
import os
import logging
from typing import Optional, Dict, Any, List

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import custom modules
try:
    from config import settings
    from utils.auth import AuthManager
    from utils.session import SessionManager
    from utils.places_client import get_places_client, get_demo_places
    from utils.simple_search import SimpleSearchEngine
    from utils.llm_client import LLMManager
    from components.map_component import (
        render_interactive_map, render_map_controls, get_map_center, calculate_map_bounds,
        render_location_search, render_directions_panel
    )
    from components.tourist_guide_component import render_tourist_guide_tab, render_tourist_search
    from components.historical_component import render_then_and_now_section, render_historical_timeline
except ImportError as e:
    st.error(f"Import error: {e}")
    st.stop()


def initialize_app():
    """Initialize the Streamlit app with configuration"""
    st.set_page_config(
        page_title="WanderWise+ 🌍",
        page_icon="🌍",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Beautiful Dark Theme CSS for Attractive Tourist Interface
    st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&family=Dancing+Script:wght@400;500;600;700&display=swap');

    /* Dark Theme Variables */
    :root {
        --bg-primary: #0f1419;
        --bg-secondary: #1a1f2e;
        --bg-tertiary: #252b3d;
        --accent-primary: #00d4ff;
        --accent-secondary: #ff6b6b;
        --accent-tertiary: #4ecdc4;
        --text-primary: #ffffff;
        --text-secondary: #b8c5d1;
    }

    /* Main App Background */
    .stApp {
        background: linear-gradient(135deg, #0f1419 0%, #1a1f2e 50%, #252b3d 100%);
        color: var(--text-primary);
    }

    /* Global Styles */
    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 2rem;
        max-width: 1200px;
        background: transparent;
    }

    /* Beautiful Header with Travel Theme */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        padding: 3rem 2rem;
        border-radius: 25px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.4);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }

    .main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.15) 0%, transparent 70%);
        animation: float 8s ease-in-out infinite;
    }

    @keyframes float {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-25px) rotate(180deg); }
    }

    .main-header h1 {
        margin: 0;
        font-size: 3.8rem;
        font-weight: 700;
        font-family: 'Dancing Script', cursive;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.4);
        position: relative;
        z-index: 1;
    }

    .main-header p {
        margin: 1rem 0 0 0;
        font-size: 1.4rem;
        opacity: 0.95;
        font-family: 'Poppins', sans-serif;
        font-weight: 300;
        position: relative;
        z-index: 1;
        text-shadow: 1px 1px 3px rgba(0,0,0,0.3);
    }

    /* Beautiful Dark Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background: var(--bg-secondary);
        padding: 1rem;
        border-radius: 20px;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.4);
        border: 1px solid rgba(0, 212, 255, 0.2);
    }

    .stTabs [data-baseweb="tab"] {
        height: 60px;
        padding: 0 24px;
        background: transparent;
        border-radius: 15px;
        color: var(--text-secondary);
        font-weight: 500;
        font-family: 'Poppins', sans-serif;
        border: 1px solid transparent;
        transition: all 0.4s ease;
    }

    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(0, 212, 255, 0.1);
        color: var(--accent-primary);
        border-color: rgba(0, 212, 255, 0.3);
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #00d4ff 0%, #4ecdc4 100%);
        color: var(--bg-primary);
        box-shadow: 0 6px 20px rgba(0, 212, 255, 0.4);
        font-weight: 600;
        border-color: rgba(255, 255, 255, 0.2);
    }

    /* Beautiful Dark Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #00d4ff 0%, #4ecdc4 100%);
        color: var(--bg-primary);
        border: none;
        border-radius: 30px;
        padding: 0.8rem 2rem;
        font-weight: 600;
        font-family: 'Poppins', sans-serif;
        font-size: 1rem;
        transition: all 0.4s ease;
        box-shadow: 0 6px 20px rgba(0, 212, 255, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #4ecdc4 0%, #00d4ff 100%);
        transform: translateY(-3px) scale(1.02);
        box-shadow: 0 12px 30px rgba(0, 212, 255, 0.5);
    }

    /* Beautiful Dark Input Fields */
    .stTextInput > div > div > input {
        background: var(--bg-tertiary);
        border-radius: 20px;
        border: 2px solid rgba(0, 212, 255, 0.3);
        padding: 1rem;
        color: var(--text-primary);
        font-family: 'Poppins', sans-serif;
        transition: all 0.3s ease;
    }

    .stTextInput > div > div > input:focus {
        border-color: var(--accent-primary);
        box-shadow: 0 0 0 4px rgba(0, 212, 255, 0.2);
        background: var(--bg-secondary);
    }

    /* Beautiful Dark Messages */
    .stSuccess {
        background: linear-gradient(135deg, #4ecdc4 0%, #44a08d 100%);
        color: white;
        border-radius: 20px;
        padding: 1rem;
        border: 1px solid rgba(78, 205, 196, 0.3);
        box-shadow: 0 8px 25px rgba(78, 205, 196, 0.3);
    }

    .stInfo {
        background: linear-gradient(135deg, #00d4ff 0%, #0099cc 100%);
        color: white;
        border-radius: 20px;
        padding: 1rem;
        border: 1px solid rgba(0, 212, 255, 0.3);
        box-shadow: 0 8px 25px rgba(0, 212, 255, 0.3);
    }

    .stWarning {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a52 100%);
        color: white;
        border-radius: 20px;
        padding: 1rem;
        border: 1px solid rgba(255, 107, 107, 0.3);
        box-shadow: 0 8px 25px rgba(255, 107, 107, 0.3);
    }

    /* Beautiful Dark Travel Cards */
    .travel-card {
        background: linear-gradient(145deg, var(--bg-secondary) 0%, var(--bg-tertiary) 100%);
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.4);
        margin: 1.5rem 0;
        border: 1px solid rgba(0, 212, 255, 0.2);
        transition: all 0.4s ease;
        position: relative;
        overflow: hidden;
    }

    .travel-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 3px;
        background: linear-gradient(90deg, #00d4ff 0%, #4ecdc4 50%, #ff6b6b 100%);
    }

    .travel-card:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 15px 40px rgba(0, 212, 255, 0.3);
        border-color: var(--accent-primary);
    }

    /* Text Colors for Dark Theme */
    h1, h2, h3, h4, h5, h6 {
        color: var(--text-primary) !important;
        font-family: 'Poppins', sans-serif;
    }

    p, span, div {
        color: var(--text-secondary) !important;
    }

    /* Divider styling */
    hr {
        border-color: rgba(0, 212, 255, 0.3) !important;
        margin: 2rem 0;
    }

    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, var(--bg-secondary) 0%, var(--bg-tertiary) 100%);
        border-right: 1px solid rgba(0, 212, 255, 0.2);
    }

    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }

    ::-webkit-scrollbar-track {
        background: var(--bg-secondary);
    }

    ::-webkit-scrollbar-thumb {
        background: var(--accent-primary);
        border-radius: 4px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: var(--accent-tertiary);
    }

    /* Mobile Responsive */
    @media (max-width: 768px) {
        .main-header h1 {
            font-size: 2.5rem;
        }

        .main-header p {
            font-size: 1.1rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)


def check_api_keys():
    """Check places API configuration"""
    try:
        places_client = get_places_client()
        provider_info = places_client.get_provider_info()

        st.info(f"🔧 Using **{provider_info['name']}** for place data")

        if not places_client.is_available():
            st.warning("⚠️ No places API configured. Using demo data.")
            st.info("For real data, configure one of these APIs in your .env file:")
            st.markdown("""
            - **OpenStreetMap**: Free, no API key needed (already active)
            - **Google Places**: $200 free credit monthly
            - **Foursquare**: 1,000 requests/day free
            """)

        return True
    except Exception as e:
        st.error(f"Configuration error: {e}")
        return False


def render_sidebar():
    """Render the sidebar with basic controls"""
    with st.sidebar:
        st.subheader("🌍 WanderWise+ Controls")
        
        # Location search
        render_location_search()

        # Search radius
        st.subheader("🔍 Search Settings")
        radius = st.slider(
            "Search radius (meters)",
            min_value=100,
            max_value=5000,
            value=st.session_state.get('search_radius', 1000),
            step=100
        )
        st.session_state.search_radius = radius
        
        # Category selection
        st.subheader("🏷️ Category")
        category = st.selectbox(
            "Select category:",
            ["All", "Restaurants", "Attractions", "Museums", "Parks", "Shopping", "Nightlife", "Cafes"],
            index=0
        )
        st.session_state.selected_category = category

        # Provider info
        places_client = get_places_client()
        provider_info = places_client.get_provider_info()

        with st.expander("ℹ️ Places Data Source"):
            st.write(f"**Provider**: {provider_info['name']}")
            st.write(f"**Quality**: {provider_info.get('data_quality', 'Unknown')}")
            st.write(f"**Free Tier**: {provider_info.get('free_tier', 'Unknown')}")

            available_providers = places_client.get_available_providers()
            if len(available_providers) > 1:
                st.write("**Available providers**:")
                for provider in available_providers:
                    st.write(f"- {provider}")

                # Provider switching
                new_provider = st.selectbox(
                    "Switch provider:",
                    available_providers,
                    index=available_providers.index(places_client.provider) if places_client.provider in available_providers else 0
                )

                if st.button("Switch Provider") and new_provider != places_client.provider:
                    if places_client.switch_provider(new_provider):
                        st.success(f"Switched to {new_provider}")
                        st.rerun()
                    else:
                        st.error(f"Failed to switch to {new_provider}")


def render_search_interface():
    """Render the main search interface"""
    st.subheader("🔍 Find Amazing Places")

    # Location selection first
    col1, col2 = st.columns([2, 1])

    with col1:
        # Location input
        search_location = st.text_input(
            "📍 Search Location:",
            value=st.session_state.get('current_location', 'Coimbatore'),
            placeholder="Enter city name (e.g., Coimbatore, Mumbai, Delhi)",
            help="Specify the city where you want to search for places"
        )

    with col2:
        if st.button("🌍 Set Location"):
            if search_location:
                from utils.geocoding_service import get_geocoding_service
                geocoding_service = get_geocoding_service()
                coords = geocoding_service.geocode_address(search_location)

                if coords:
                    st.session_state.map_center = coords
                    st.session_state.current_location = search_location
                    st.success(f"📍 Location set to {search_location}")
                    st.rerun()
                else:
                    st.error(f"Could not find location: {search_location}")

    # Search mode selection
    search_mode = st.radio(
        "Search Mode:",
        ["🏪 General Places", "🏛️ Tourist Attractions"],
        horizontal=True,
        help="Choose between general place search or tourist-focused attractions"
    )

    # Search input
    col1, col2 = st.columns([4, 1])

    with col1:
        if search_mode == "🏛️ Tourist Attractions":
            query = st.text_input(
                "Search for tourist attractions:",
                placeholder="e.g., museums in Paris, landmarks in London, monuments...",
                key="search_query"
            )
        else:
            query = st.text_input(
                "What are you looking for?",
                placeholder="e.g., best Italian restaurants, museums, coffee shops...",
                key="search_query"
            )

    with col2:
        search_button = st.button("🔍 Search", type="primary")

    # Handle quick search from buttons
    if 'quick_search_query' in st.session_state:
        query = st.session_state.quick_search_query
        del st.session_state.quick_search_query
        search_button = True

    # Beautiful Location-aware Quick Search Section
    current_location = st.session_state.get('current_location', 'Coimbatore')

    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #1a1f2e 0%, #252b3d 100%);
                padding: 2.5rem; border-radius: 25px; margin: 1.5rem 0;
                box-shadow: 0 8px 30px rgba(0, 0, 0, 0.4); text-align: center;
                border: 1px solid rgba(0, 212, 255, 0.2);
                position: relative; overflow: hidden;">
        <div style="position: absolute; top: 0; left: 0; right: 0; height: 3px;
                    background: linear-gradient(90deg, #00d4ff 0%, #4ecdc4 50%, #ff6b6b 100%);"></div>
        <h3 style="color: #ffffff; font-family: 'Poppins', sans-serif;
                   font-weight: 600; margin-bottom: 0.8rem; font-size: 1.4rem;
                   text-shadow: 2px 2px 4px rgba(0,0,0,0.3);">
            🚀 Quick Discover in {current_location}
        </h3>
        <p style="color: #b8c5d1; font-size: 1.1rem; margin: 0; opacity: 0.9;
                  text-shadow: 1px 1px 2px rgba(0,0,0,0.2);">
            ✨ What adventure awaits you today? ✨
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("🍽️ Delicious Food", key="quick_restaurants", help="Find amazing restaurants and local cuisine"):
            st.session_state.quick_search_query = f"restaurants in {current_location}"
            st.rerun()

    with col2:
        if st.button("🏛️ Must-See Places", key="quick_attractions", help="Discover iconic attractions and hidden gems"):
            st.session_state.quick_search_query = f"tourist attractions in {current_location}"
            st.rerun()

    with col3:
        if st.button("🛍️ Shopping Fun", key="quick_shopping", help="Explore markets, malls, and unique shops"):
            st.session_state.quick_search_query = f"shopping in {current_location}"
            st.rerun()

    with col4:
        if st.button("🏨 Perfect Stay", key="quick_hotels", help="Find comfortable accommodations"):
            st.session_state.quick_search_query = f"hotels in {current_location}"
            st.rerun()

    # Quick search buttons based on mode
    if search_mode == "🏛️ Tourist Attractions":
        st.markdown('<p style="color: #00d4ff; font-weight: 600; font-size: 1.1rem; margin: 1.5rem 0 1rem 0;">🏛️ Quick Tourist Searches:</p>', unsafe_allow_html=True)
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            if st.button("🏛️ Museums"):
                perform_tourist_search("museums")
                return

        with col2:
            if st.button("🏰 Landmarks"):
                perform_tourist_search("landmarks")
                return

        with col3:
            if st.button("🌳 Parks"):
                perform_tourist_search("parks")
                return

        with col4:
            if st.button("🎭 Culture"):
                perform_tourist_search("cultural sites")
                return
    else:
        st.markdown('<p style="color: #00d4ff; font-weight: 600; font-size: 1.1rem; margin: 1.5rem 0 1rem 0;">🚀 Quick Searches:</p>', unsafe_allow_html=True)
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            if st.button("🍽️ Restaurants"):
                perform_search("restaurants")
                return

        with col2:
            if st.button("🏛️ Attractions"):
                perform_search("tourist attractions")
                return

        with col3:
            if st.button("☕ Coffee"):
                perform_search("coffee shops")
                return

        with col4:
            if st.button("🛍️ Shopping"):
                perform_search("shopping")
                return
    
    # Perform search
    if search_button and query:
        if search_mode == "🏛️ Tourist Attractions":
            perform_tourist_search(query)
        else:
            perform_search(query)


def perform_search(query: str):
    """Perform search using the configured places API"""
    try:
        with st.spinner("🔍 Searching for places..."):
            # Get places client
            places_client = get_places_client()

            places = []

            if places_client.is_available():
                # Parse location-based queries like "restaurants in coimbatore"
                search_location = None
                search_query = query

                # Check if query contains location indicators
                location_indicators = [" in ", " near ", " at ", " around "]
                for indicator in location_indicators:
                    if indicator in query.lower():
                        parts = query.lower().split(indicator, 1)
                        if len(parts) == 2:
                            search_query = parts[0].strip()
                            search_location = parts[1].strip()
                            break

                # If we found a location, geocode it and search there
                if search_location:
                    from utils.geocoding_service import get_geocoding_service
                    geocoding_service = get_geocoding_service()
                    coords = geocoding_service.geocode_address(search_location)

                    if coords:
                        lat, lon = coords
                        # Update map center to the searched location
                        st.session_state.map_center = coords
                        st.session_state.current_location = search_location
                        st.success(f"🌍 Searching in {search_location.title()}")
                    else:
                        st.warning(f"Could not find location: {search_location}")
                        # Use current map center as fallback
                        center_coords = st.session_state.get('map_center', (11.0018115, 76.9628425))  # Default to Coimbatore
                        lat, lon = center_coords
                else:
                    # If no location specified in query, use current location context
                    current_location = st.session_state.get('current_location', 'Coimbatore')
                    if current_location and current_location.lower() != 'times square, new york':
                        # Use the current location for search
                        search_location = current_location
                        from utils.geocoding_service import get_geocoding_service
                        geocoding_service = get_geocoding_service()
                        coords = geocoding_service.geocode_address(search_location)
                        if coords:
                            lat, lon = coords
                            st.info(f"🌍 Searching for {search_query} in {current_location}")
                        else:
                            center_coords = st.session_state.get('map_center', (11.0018115, 76.9628425))  # Default to Coimbatore
                            lat, lon = center_coords
                    else:
                        # Use current map center coordinates
                        center_coords = st.session_state.get('map_center', (11.0018115, 76.9628425))  # Default to Coimbatore
                        lat, lon = center_coords

                radius = st.session_state.get('search_radius', 5000)  # Increased radius for better results

                # Try text search first (better for Foursquare)
                if hasattr(places_client.client, 'search_text') and search_location:
                    places = places_client.client.search_text(
                        query=search_query,
                        near=search_location,
                        limit=20
                    )

                # If no results from text search, try nearby search
                if not places:
                    # Search based on category
                    category = st.session_state.get('selected_category', 'All')
                    if category != 'All':
                        places = places_client.search_by_category(
                            lat, lon, category.lower(), radius, limit=20
                        )
                    else:
                        places = places_client.search_nearby(
                            lat, lon, radius, query=search_query, limit=20
                        )

                # If still no results and searching in Coimbatore, show sample places
                if not places and search_location and 'coimbatore' in search_location.lower():
                    st.warning("No live results found. Showing sample Coimbatore places:")
                    from utils.places_client import get_coimbatore_places
                    coimbatore_places = get_coimbatore_places()
                    # Filter based on search query
                    if search_query:
                        query_lower = search_query.lower()
                        places = [p for p in coimbatore_places if query_lower in p['name'].lower() or
                                 any(query_lower in cat['name'].lower() for cat in p['categories'])]
                    else:
                        places = coimbatore_places
            else:
                # Use demo data if no API available
                current_location = st.session_state.get('current_location', 'Coimbatore')

                if 'coimbatore' in current_location.lower():
                    st.info("🏛️ Showing sample places in Coimbatore - configure Foursquare API for more results")
                    from utils.places_client import get_coimbatore_places
                    demo_places = get_coimbatore_places()
                else:
                    st.info("Using demo data - configure an API key for real places")
                    demo_places = get_demo_places()

                # Filter demo places based on query
                if query:
                    query_lower = query.lower()
                    places = [p for p in demo_places if query_lower in p['name'].lower() or
                             any(query_lower in cat['name'].lower() for cat in p['categories'])]
                else:
                    places = demo_places

            # Store results
            st.session_state.search_results = places
            st.session_state.last_query = query

            # Display results
            display_search_results(places, query)

    except Exception as e:
        st.error(f"Search failed: {e}")
        logger.error(f"Search error: {e}")


def perform_tourist_search(query: str):
    """Perform tourist-focused search with detailed attraction information"""
    try:
        from utils.tourist_guide import get_tourist_guide_service

        # Get current location
        current_location = st.session_state.get('current_location', 'New York')

        # First try to get detailed tourist information
        tourist_service = get_tourist_guide_service()

        # Check if this is a known tourist attraction
        attraction_info = tourist_service.get_tourist_attraction_info(query, current_location)

        if attraction_info:
            # Display detailed tourist information
            st.success(f"Found detailed information for: {attraction_info.name}")

            from components.tourist_guide_component import display_attraction_card
            display_attraction_card(attraction_info, 0)

            # Also show on map if coordinates available
            coordinates = tourist_service.get_attraction_coordinates(attraction_info.name)
            if coordinates:
                st.session_state.map_center = coordinates
                st.info("💡 Location updated on map! Check the 'Interactive Map' tab.")
        else:
            # Fall back to regular search but with tourist context
            full_query = f"{query} tourist attractions in {current_location}"
            st.info(f"🔍 Searching for: {full_query}")
            perform_search(full_query)

    except Exception as e:
        st.error(f"Tourist search failed: {e}")
        logger.error(f"Tourist search error: {e}")


def display_search_results(places: List, query: str):
    """Display search results"""
    if not places:
        st.warning("No places found. Try adjusting your search or location.")
        return

    st.success(f"Found {len(places)} places for '{query}'")

    # Show mini map preview
    if st.checkbox("🗺️ Show Map Preview", value=True):
        center_lat, center_lon, zoom = calculate_map_bounds(places)
        mini_map = render_interactive_map(
            center_lat=center_lat,
            center_lon=center_lon,
            places=places[:10],  # Limit to first 10 for performance
            zoom=zoom
        )
        st.info("💡 Switch to the 'Interactive Map' tab for full map features!")
    
    # Display places
    for i, place in enumerate(places, 1):
        with st.expander(f"{i}. {place.name}", expanded=i <= 3):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # Place details
                if place.categories:
                    categories = [cat.get('name', '') for cat in place.categories[:2]]
                    st.write(f"**Type:** {', '.join(categories)}")
                
                if hasattr(place, 'location') and place.location:
                    if place.location.get('address'):
                        st.write(f"**Address:** {place.location['address']}")
                
                if hasattr(place, 'rating') and place.rating:
                    stars = "⭐" * min(int(place.rating / 2), 5)
                    st.write(f"**Rating:** {place.rating}/10 {stars}")
                
                if hasattr(place, 'distance') and place.distance:
                    if place.distance < 1000:
                        st.write(f"**Distance:** {place.distance}m")
                    else:
                        st.write(f"**Distance:** {place.distance/1000:.1f}km")
                
                if hasattr(place, 'description') and place.description:
                    st.write(f"**Description:** {place.description}")
            
            with col2:
                if st.button(f"➕ Add to Itinerary", key=f"add_{i}"):
                    add_to_itinerary(place)
                
                if st.button(f"ℹ️ More Details", key=f"details_{i}"):
                    show_place_details(place)


def add_to_itinerary(place):
    """Add place to itinerary"""
    if 'itinerary' not in st.session_state:
        st.session_state.itinerary = []
    
    # Check if already in itinerary
    place_id = getattr(place, 'fsq_id', f"place_{len(st.session_state.itinerary)}")
    if not any(item.get('id') == place_id for item in st.session_state.itinerary):
        place_dict = {
            'id': place_id,
            'name': place.name,
            'categories': getattr(place, 'categories', []),
            'location': getattr(place, 'location', {}),
            'rating': getattr(place, 'rating', None)
        }
        st.session_state.itinerary.append(place_dict)
        st.success(f"Added {place.name} to your itinerary!")
    else:
        st.warning(f"{place.name} is already in your itinerary!")


def show_place_details(place):
    """Show detailed place information"""
    st.session_state.selected_place = place
    st.session_state.show_details = True


def render_itinerary():
    """Render the itinerary section"""
    st.subheader("📋 Your Itinerary")
    
    itinerary = st.session_state.get('itinerary', [])
    
    if not itinerary:
        st.info("Your itinerary is empty. Search for places and add them to get started!")
        return
    
    st.write(f"**{len(itinerary)} places in your itinerary:**")
    
    for i, place in enumerate(itinerary, 1):
        with st.container():
            col1, col2 = st.columns([4, 1])
            
            with col1:
                st.write(f"**{i}. {place['name']}**")
                if place.get('categories'):
                    categories = [cat.get('name', '') for cat in place['categories'][:2]]
                    st.caption(f"Type: {', '.join(categories)}")
            
            with col2:
                if st.button("🗑️", key=f"remove_{i}", help="Remove from itinerary"):
                    st.session_state.itinerary.pop(i-1)
                    st.rerun()
    
    # Itinerary actions
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ Clear All"):
            st.session_state.itinerary = []
            st.rerun()
    
    with col2:
        if st.button("📄 Export"):
            export_itinerary()


def render_map_tab():
    """Render the interactive map tab"""
    st.subheader("🗺️ Interactive Map")

    # Get current places and map center
    places = st.session_state.get('search_results', [])
    itinerary = st.session_state.get('itinerary', [])

    # Filter places if "show itinerary only" is enabled
    if st.session_state.get('show_itinerary_only', False):
        # Show only itinerary places
        display_places = itinerary
        st.info(f"Showing {len(itinerary)} places from your itinerary")
    else:
        # Show search results
        display_places = places
        if places:
            st.info(f"Showing {len(places)} search results")
        else:
            st.info("Search for places to see them on the map!")

    # Get map center
    center_lat, center_lon = get_map_center()

    # Calculate optimal bounds if we have places
    if display_places:
        center_lat, center_lon, zoom = calculate_map_bounds(display_places)
    else:
        zoom = 13

    # Check if directions should be shown
    show_directions = st.session_state.get('show_directions', False)
    selected_place_for_directions = st.session_state.get('selected_place_for_directions')

    # Render the map
    map_data = render_interactive_map(
        center_lat=center_lat,
        center_lon=center_lon,
        places=display_places,
        zoom=zoom,
        show_directions=show_directions,
        selected_place=selected_place_for_directions
    )

    # Handle map interactions
    if map_data and map_data.get('last_clicked'):
        clicked_lat = map_data['last_clicked']['lat']
        clicked_lng = map_data['last_clicked']['lng']

        # Update map center
        st.session_state.map_center = (clicked_lat, clicked_lng)

        # Show clicked coordinates
        st.success(f"📍 Map clicked at: {clicked_lat:.4f}, {clicked_lng:.4f}")
        st.info("💡 You can search for places at this location using the search controls!")

    # Directions panel
    render_directions_panel(display_places)

    # Map controls
    render_map_controls()

    # Quick stats
    if display_places:
        st.markdown("### 📊 Map Statistics")
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Places", len(display_places))

        with col2:
            categories = set()
            for place in display_places:
                if hasattr(place, 'categories'):
                    place_categories = place.categories
                elif hasattr(place, 'get'):
                    place_categories = place.get('categories', [])
                else:
                    place_categories = []

                for cat in place_categories:
                    if isinstance(cat, dict):
                        categories.add(cat.get('name', ''))
                    else:
                        categories.add(getattr(cat, 'name', ''))
            st.metric("Categories", len(categories))

        with col3:
            in_itinerary = len([p for p in display_places if any(
                item.get('id') == p.get('place_id', p.get('osm_id', p.get('fsq_id', '')))
                for item in itinerary
            )])
            st.metric("In Itinerary", in_itinerary)


def render_then_and_now_tab():
    """Render the Then & Now historical comparison tab"""
    from components.historical_component import render_then_and_now_section, render_historical_timeline

    # Add location selector for historical data
    st.subheader("🌍 Select Location for Historical Comparison")

    # Available cities with historical data
    available_cities = ["Coimbatore", "Mumbai", "Delhi", "Agra", "Thanjavur"]

    # Location selector
    selected_location = st.selectbox(
        "Choose a city to explore its historical transformation:",
        available_cities,
        index=0,
        help="Select a city to see how its landmarks have changed over time"
    )

    st.divider()

    # Render the main Then & Now section
    render_then_and_now_section(selected_location)

    # Add timeline section
    st.divider()
    render_historical_timeline()


def render_ai_setup_tab():
    """Render the AI setup and configuration tab"""
    st.subheader("⚙️ AI Setup for Enhanced Tourist Information")

    # Check current AI service status
    from utils.deepseek_tourist_service import get_deepseek_tourist_service
    from utils.openai_tourist_service import get_openai_tourist_service

    deepseek_service = get_deepseek_tourist_service()
    openai_service = get_openai_tourist_service()

    # Status indicators
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🚀 DeepSeek AI")
        if deepseek_service.is_enabled():
            st.success("✅ DeepSeek AI is configured and ready!")
            st.info("🎯 DeepSeek will be used for generating tourist attractions")
        else:
            st.warning("⚠️ DeepSeek AI not configured")

    with col2:
        st.markdown("### 🤖 OpenAI")
        if openai_service.is_enabled():
            st.success("✅ OpenAI is configured and ready!")
            if not deepseek_service.is_enabled():
                st.info("🎯 OpenAI will be used as fallback for tourist attractions")
        else:
            st.warning("⚠️ OpenAI not configured")

    st.divider()

    # Setup instructions
    st.markdown("### 🔧 Setup Instructions")

    setup_option = st.radio(
        "Choose your preferred AI service:",
        ["🚀 DeepSeek AI (Recommended)", "🤖 OpenAI"],
        help="DeepSeek is recommended for cost-effectiveness and quality"
    )

    if setup_option == "🚀 DeepSeek AI (Recommended)":
        st.markdown("""
        #### Why DeepSeek?
        - **🆓 Free Tier**: Generous free usage limits
        - **🚀 Fast Response**: Quick API responses
        - **🎯 High Quality**: Detailed tourist information
        - **💰 Cost Effective**: Much cheaper than OpenAI

        #### Setup Steps:
        1. **Sign Up**: Go to [DeepSeek Platform](https://platform.deepseek.com/)
        2. **Get API Key**: Create account → API Keys → Create New Key
        3. **Configure**: Add your API key to `.env` file:
        ```
        DEEPSEEK_API_KEY=sk-your-actual-api-key-here
        ```
        4. **Restart**: Restart the app to apply changes
        """)

    else:  # OpenAI
        st.markdown("""
        #### OpenAI Setup:
        1. **Sign Up**: Go to [OpenAI Platform](https://platform.openai.com/)
        2. **Get API Key**: Account → API Keys → Create New Key
        3. **Configure**: Add your API key to `.env` file:
        ```
        OPENAI_API_KEY=sk-your-actual-api-key-here
        ```
        4. **Restart**: Restart the app to apply changes
        """)


def export_itinerary():
    """Export itinerary as text"""
    itinerary = st.session_state.get('itinerary', [])
    if not itinerary:
        st.warning("No places in itinerary to export!")
        return

    export_text = "My WanderWise+ Itinerary\n"
    export_text += "=" * 30 + "\n\n"

    for i, place in enumerate(itinerary, 1):
        export_text += f"{i}. {place['name']}\n"
        if place.get('categories'):
            categories = [cat.get('name', '') for cat in place['categories'][:2]]
            export_text += f"   Type: {', '.join(categories)}\n"
        if place.get('location', {}).get('address'):
            export_text += f"   Address: {place['location']['address']}\n"
        export_text += "\n"

    export_text += "Generated by WanderWise+ 🌍"

    st.text_area("Your Itinerary (copy to save):", value=export_text, height=300)


def main():
    """Main application function"""
    initialize_app()
    
    # Beautiful Header with Travel Theme
    st.markdown("""
    <div class="main-header">
        <h1>✈️ WanderWise+ ✨</h1>
        <p>🌟 Your AI-Powered Travel Companion for Magical Adventures 🌟</p>
        <p style="font-size: 1rem; margin-top: 0.5rem; opacity: 0.8;">
            🗺️ Discover • 🏛️ Explore • 📸 Experience • 💫 Remember
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Check API configuration
    if not check_api_keys():
        st.stop()
    
    # Main layout
    render_sidebar()
    
    # Main content tabs
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["🔍 Search Places", "🏛️ Tourist Guide", "⏰ Then & Now", "🗺️ Interactive Map", "📋 My Itinerary", "⚙️ AI Setup"])

    with tab1:
        render_search_interface()

    with tab2:
        render_tourist_guide_tab()

    with tab3:
        render_then_and_now_tab()

    with tab4:
        render_map_tab()

    with tab5:
        render_itinerary()

    with tab6:
        render_ai_setup_tab()

    # Show place details if selected
    if st.session_state.get('show_details') and st.session_state.get('selected_place'):
        place = st.session_state.selected_place
        with st.expander(f"📍 Details: {place.name}", expanded=True):
            st.write("**Detailed information:**")
            st.json({
                'name': place.name,
                'categories': getattr(place, 'categories', []),
                'location': getattr(place, 'location', {}),
                'rating': getattr(place, 'rating', None),
                'distance': getattr(place, 'distance', None)
            })
            
            if st.button("Close Details"):
                st.session_state.show_details = False
                st.rerun()


if __name__ == "__main__":
    main()
