#!/usr/bin/env python3
"""
Test script for map functionality
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_map_components():
    """Test map component functionality"""
    print("🗺️ Testing map components...")
    
    try:
        from components.map_component import render_interactive_map, get_place_icon, create_popup_content
        print("✅ Map components imported successfully")
        
        # Test with sample place data
        sample_place = {
            'name': 'Test Restaurant',
            'categories': [{'name': 'Restaurant'}],
            'location': {
                'latitude': 40.7580,
                'longitude': -73.9855,
                'address': '123 Test St, New York, NY'
            },
            'rating': 8.5,
            'distance': 200
        }
        
        # Test icon selection
        icon_info = get_place_icon(sample_place)
        print(f"✅ Icon selection works: {icon_info}")
        
        # Test popup content
        popup_content = create_popup_content(sample_place, 0)
        print("✅ Popup content generation works")
        
        return True
        
    except Exception as e:
        print(f"❌ Map component test failed: {e}")
        return False


def test_streamlit_folium():
    """Test streamlit-folium installation"""
    print("📦 Testing streamlit-folium...")
    
    try:
        import folium
        import streamlit_folium
        print("✅ Folium and streamlit-folium imported successfully")
        
        # Test basic map creation
        m = folium.Map(location=[40.7580, -73.9855], zoom_start=13)
        print("✅ Basic map creation works")
        
        return True
        
    except Exception as e:
        print(f"❌ Streamlit-folium test failed: {e}")
        return False


def test_places_client_with_map():
    """Test places client integration with map"""
    print("🔗 Testing places client with map...")
    
    try:
        from utils.places_client import get_places_client, get_demo_places
        from components.map_component import calculate_map_bounds
        
        # Test with demo places
        demo_places = get_demo_places()
        print(f"✅ Got {len(demo_places)} demo places")
        
        # Test map bounds calculation
        center_lat, center_lon, zoom = calculate_map_bounds(demo_places)
        print(f"✅ Map bounds calculated: center=({center_lat:.4f}, {center_lon:.4f}), zoom={zoom}")
        
        return True
        
    except Exception as e:
        print(f"❌ Places client with map test failed: {e}")
        return False


def main():
    """Run all map tests"""
    print("🗺️ WanderWise+ Map Functionality Test")
    print("=" * 50)
    
    tests = [
        ("Streamlit-Folium", test_streamlit_folium),
        ("Map Components", test_map_components),
        ("Places Client Integration", test_places_client_with_map)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Map Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All map tests passed! Interactive map is ready!")
        print("\n🗺️ Map features available:")
        print("   - Interactive Folium maps")
        print("   - Place markers with popups")
        print("   - Search radius visualization")
        print("   - Category-based icons")
        print("   - Click-to-search functionality")
    else:
        print("⚠️  Some map tests failed. Check the errors above.")
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
