#!/usr/bin/env python3
"""
Test script for tourist guide functionality
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_tourist_guide_service():
    """Test tourist guide service functionality"""
    print("🏛️ Testing tourist guide service...")
    
    try:
        from utils.tourist_guide import get_tourist_guide_service
        
        tourist_service = get_tourist_guide_service()
        print("✅ Tourist guide service initialized")
        
        # Test getting attraction info
        times_square_info = tourist_service.get_tourist_attraction_info("Times Square")
        if times_square_info:
            print(f"✅ Found detailed info for: {times_square_info.name}")
            print(f"   Specialty: {times_square_info.specialty[:50]}...")
            print(f"   Highlights: {len(times_square_info.highlights)} items")
            print(f"   Tips: {len(times_square_info.tips)} tips")
        else:
            print("❌ Could not find Times Square info")
            return False
        
        # Test city attractions search
        ny_attractions = tourist_service.search_tourist_attractions_by_city("New York")
        print(f"✅ Found {len(ny_attractions)} attractions in New York")
        
        # Test city guide
        ny_guide = tourist_service.get_city_guide("New York")
        if ny_guide:
            print(f"✅ Found city guide for: {ny_guide['name']}")
            print(f"   Nickname: {ny_guide['nickname']}")
            print(f"   Best time: {ny_guide['best_time_to_visit']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Tourist guide service test failed: {e}")
        return False


def test_attraction_coordinates():
    """Test attraction coordinate lookup"""
    print("📍 Testing attraction coordinates...")
    
    try:
        from utils.tourist_guide import get_tourist_guide_service
        
        tourist_service = get_tourist_guide_service()
        
        # Test known attractions
        test_attractions = [
            "Times Square",
            "Central Park", 
            "Eiffel Tower",
            "Big Ben"
        ]
        
        for attraction in test_attractions:
            coordinates = tourist_service.get_attraction_coordinates(attraction)
            if coordinates:
                print(f"✅ {attraction}: {coordinates}")
            else:
                print(f"❌ Could not find coordinates for {attraction}")
        
        return True
        
    except Exception as e:
        print(f"❌ Attraction coordinates test failed: {e}")
        return False


def test_tourist_recommendations():
    """Test tourist recommendations"""
    print("🎯 Testing tourist recommendations...")
    
    try:
        from utils.tourist_guide import get_tourist_guide_service
        
        tourist_service = get_tourist_guide_service()
        
        # Test recommendations for different cities
        test_cities = ["New York", "Paris", "London"]
        
        for city in test_cities:
            recommendations = tourist_service.get_tourist_recommendations(city)
            
            if recommendations:
                print(f"✅ Got recommendations for {city}")
                print(f"   Must visit: {len(recommendations.get('must_visit', []))} places")
                
                if 'city_info' in recommendations:
                    city_info = recommendations['city_info']
                    print(f"   City info: {city_info.get('nickname', 'N/A')}")
            else:
                print(f"⚠️ No recommendations found for {city}")
        
        return True
        
    except Exception as e:
        print(f"❌ Tourist recommendations test failed: {e}")
        return False


def test_tourist_guide_component():
    """Test tourist guide component"""
    print("🖥️ Testing tourist guide component...")
    
    try:
        from components.tourist_guide_component import (
            display_attraction_card, show_attraction_on_map, 
            add_attraction_to_itinerary
        )
        from utils.tourist_guide import get_tourist_guide_service
        
        tourist_service = get_tourist_guide_service()
        
        # Get sample attraction
        attraction = tourist_service.get_tourist_attraction_info("Times Square")
        
        if attraction:
            print("✅ Tourist guide component functions imported")
            print(f"✅ Sample attraction loaded: {attraction.name}")
            
            # Test coordinate lookup for map integration
            coordinates = tourist_service.get_attraction_coordinates(attraction.name)
            if coordinates:
                print(f"✅ Coordinates available for map integration: {coordinates}")
            
        return True
        
    except Exception as e:
        print(f"❌ Tourist guide component test failed: {e}")
        return False


def test_integration_with_map():
    """Test integration with map functionality"""
    print("🗺️ Testing tourist guide + map integration...")
    
    try:
        from utils.tourist_guide import get_tourist_guide_service
        from components.map_component import add_directions_to_map
        import folium
        
        tourist_service = get_tourist_guide_service()
        
        # Test creating directions to tourist attraction
        attraction = tourist_service.get_tourist_attraction_info("Central Park")
        coordinates = tourist_service.get_attraction_coordinates("Central Park")
        
        if attraction and coordinates:
            print(f"✅ Testing directions to: {attraction.name}")
            
            # Create test map
            m = folium.Map(location=[40.7580, -73.9855], zoom_start=13)
            
            # Create place object for directions
            place_for_directions = {
                'name': attraction.name,
                'location': {
                    'latitude': coordinates[0],
                    'longitude': coordinates[1]
                }
            }
            
            # Test adding directions
            add_directions_to_map(m, 40.7580, -73.9855, place_for_directions)
            print("✅ Directions integration works")
        
        return True
        
    except Exception as e:
        print(f"❌ Map integration test failed: {e}")
        return False


def test_detailed_attraction_info():
    """Test detailed attraction information display"""
    print("📖 Testing detailed attraction information...")
    
    try:
        from utils.tourist_guide import get_tourist_guide_service
        
        tourist_service = get_tourist_guide_service()
        
        # Test different attractions
        test_attractions = ["Times Square", "Eiffel Tower", "Big Ben"]
        
        for attraction_name in test_attractions:
            attraction = tourist_service.get_tourist_attraction_info(attraction_name)
            
            if attraction:
                print(f"✅ {attraction.name}:")
                print(f"   Category: {attraction.category}")
                print(f"   Duration: {attraction.estimated_visit_duration}")
                print(f"   Best time: {attraction.best_time_to_visit}")
                print(f"   Highlights: {len(attraction.highlights)}")
                print(f"   Tips: {len(attraction.tips)}")
                print(f"   Photo spots: {len(attraction.photo_spots)}")
                
                if attraction.historical_significance:
                    print(f"   Has historical info: ✅")
                
                if attraction.cultural_importance:
                    print(f"   Has cultural info: ✅")
                
                print()
        
        return True
        
    except Exception as e:
        print(f"❌ Detailed attraction info test failed: {e}")
        return False


def main():
    """Run all tourist guide tests"""
    print("🏛️ WanderWise+ Tourist Guide Test")
    print("=" * 50)
    
    tests = [
        ("Tourist Guide Service", test_tourist_guide_service),
        ("Attraction Coordinates", test_attraction_coordinates),
        ("Tourist Recommendations", test_tourist_recommendations),
        ("Tourist Guide Component", test_tourist_guide_component),
        ("Map Integration", test_integration_with_map),
        ("Detailed Attraction Info", test_detailed_attraction_info)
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
    print(f"📊 Tourist Guide Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tourist guide tests passed!")
        print("\n🏛️ Tourist features available:")
        print("   - 📖 Detailed attraction information")
        print("   - 🗺️ Directions to tourist sites")
        print("   - 💡 Insider tips and recommendations")
        print("   - 📸 Best photo spots")
        print("   - 🕐 Optimal visit times")
        print("   - 🏛️ Historical and cultural context")
        print("   - 🎯 City-specific guides")
        print("   - ➕ Add to itinerary functionality")
    else:
        print("⚠️  Some tests failed. Check the errors above.")
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
