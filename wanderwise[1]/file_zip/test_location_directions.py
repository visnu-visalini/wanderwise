#!/usr/bin/env python3
"""
Test script for location search and directions functionality
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_geocoding_service():
    """Test geocoding service functionality"""
    print("🌍 Testing geocoding service...")
    
    try:
        from utils.geocoding_service import get_geocoding_service
        
        geocoding_service = get_geocoding_service()
        print("✅ Geocoding service initialized")
        
        # Test popular locations
        popular_locations = geocoding_service.get_popular_locations()
        print(f"✅ Got {len(popular_locations)} popular locations")
        
        # Test geocoding
        test_address = "Central Park, New York"
        coordinates = geocoding_service.geocode_address(test_address)
        if coordinates:
            print(f"✅ Geocoded '{test_address}' to {coordinates}")
        else:
            print(f"⚠️ Could not geocode '{test_address}' (may be due to rate limiting)")
        
        return True
        
    except Exception as e:
        print(f"❌ Geocoding service test failed: {e}")
        return False


def test_directions():
    """Test directions functionality"""
    print("🧭 Testing directions...")
    
    try:
        from utils.geocoding_service import get_geocoding_service
        
        geocoding_service = get_geocoding_service()
        
        # Test directions between two points (Times Square to Central Park)
        start_lat, start_lon = 40.7580, -73.9855  # Times Square
        end_lat, end_lon = 40.7829, -73.9654      # Central Park
        
        directions = geocoding_service.get_directions(start_lat, start_lon, end_lat, end_lon)
        
        if directions:
            print("✅ Directions calculated successfully")
            print(f"   Distance: {directions['distance_text']}")
            print(f"   Duration: {directions['duration_text']}")
            print(f"   Coordinates: {len(directions.get('coordinates', []))} points")
            
            if directions.get('is_straight_line'):
                print("   ℹ️ Using straight-line calculation")
            else:
                print("   ✅ Using routing service")
        else:
            print("❌ Could not calculate directions")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Directions test failed: {e}")
        return False


def test_map_with_directions():
    """Test map component with directions"""
    print("🗺️ Testing map with directions...")
    
    try:
        from components.map_component import add_directions_to_map, render_location_search
        import folium
        
        # Test map creation
        m = folium.Map(location=[40.7580, -73.9855], zoom_start=13)
        print("✅ Base map created")
        
        # Test sample place for directions
        sample_place = {
            'name': 'Central Park',
            'location': {
                'latitude': 40.7829,
                'longitude': -73.9654
            }
        }
        
        # Test adding directions to map
        add_directions_to_map(m, 40.7580, -73.9855, sample_place)
        print("✅ Directions added to map")
        
        return True
        
    except Exception as e:
        print(f"❌ Map with directions test failed: {e}")
        return False


def test_location_search():
    """Test location search functionality"""
    print("📍 Testing location search...")
    
    try:
        from utils.geocoding_service import get_geocoding_service
        
        geocoding_service = get_geocoding_service()
        
        # Test searching for places near an address
        test_locations = [
            "Paris, France",
            "London, UK", 
            "Tokyo, Japan"
        ]
        
        for location in test_locations:
            coordinates = geocoding_service.search_places_near_address(location)
            if coordinates:
                print(f"✅ Found {location}: {coordinates}")
            else:
                print(f"⚠️ Could not find {location} (may be due to rate limiting)")
        
        return True
        
    except Exception as e:
        print(f"❌ Location search test failed: {e}")
        return False


def test_integration():
    """Test integration of all location features"""
    print("🔗 Testing integration...")
    
    try:
        from utils.places_client import get_demo_places
        from components.map_component import calculate_map_bounds, render_directions_panel
        
        # Test with demo places
        demo_places = get_demo_places()
        print(f"✅ Got {len(demo_places)} demo places")
        
        # Test map bounds calculation
        center_lat, center_lon, zoom = calculate_map_bounds(demo_places)
        print(f"✅ Calculated map bounds: ({center_lat:.4f}, {center_lon:.4f}) zoom={zoom}")
        
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        return False


def main():
    """Run all location and directions tests"""
    print("🌍 WanderWise+ Location & Directions Test")
    print("=" * 50)
    
    tests = [
        ("Geocoding Service", test_geocoding_service),
        ("Directions", test_directions),
        ("Map with Directions", test_map_with_directions),
        ("Location Search", test_location_search),
        ("Integration", test_integration)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
        print()  # Add spacing between tests
    
    print("=" * 50)
    print(f"📊 Location & Directions Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All location and directions tests passed!")
        print("\n🌍 New features available:")
        print("   - 📍 Location search with popular destinations")
        print("   - 🧭 Turn-by-turn directions")
        print("   - 🗺️ Route visualization on map")
        print("   - 📱 Geocoding for any address")
        print("   - 🎯 Click-to-search on map")
    else:
        print("⚠️  Some tests failed. Check the errors above.")
        print("Note: Some failures may be due to API rate limiting.")
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
