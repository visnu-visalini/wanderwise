#!/usr/bin/env python3
"""
Demo script for WanderWise+ functionality
"""
import os
import sys
from datetime import datetime
from typing import List, Dict, Any

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.foursquare_client import FoursquareClient, Place
from utils.llm_client import LLMManager
from utils.route_optimizer import RouteOptimizer
from utils.weather_client import WeatherClient
from config import settings


def demo_foursquare_search():
    """Demo Foursquare API search functionality"""
    print("🔍 Demo: Foursquare Places Search")
    print("-" * 40)
    
    try:
        client = FoursquareClient()
        
        # Search for restaurants in Times Square, NYC
        lat, lon = 40.7580, -73.9855  # Times Square coordinates
        print(f"Searching for restaurants near Times Square ({lat}, {lon})...")
        
        places = client.search_by_category(lat, lon, "restaurants", radius=500, limit=5)
        
        if places:
            print(f"Found {len(places)} restaurants:")
            for i, place in enumerate(places, 1):
                print(f"{i}. {place.name}")
                if place.categories:
                    categories = [cat.get('name', '') for cat in place.categories[:2]]
                    print(f"   Categories: {', '.join(categories)}")
                if place.rating:
                    print(f"   Rating: {place.rating}/10")
                if place.distance:
                    print(f"   Distance: {place.distance}m")
                print()
        else:
            print("No places found. Check your Foursquare API key configuration.")
            
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure your Foursquare API key is configured in .env file")


def demo_llm_integration():
    """Demo LLM integration"""
    print("🤖 Demo: LLM Integration")
    print("-" * 40)
    
    try:
        llm_manager = LLMManager()
        
        # Check available clients
        available = llm_manager.get_available_clients()
        print(f"Available LLM clients: {available}")
        
        if available:
            # Generate a travel response
            query = "I'm looking for good Italian restaurants in Manhattan"
            print(f"Query: {query}")
            print("Generating response...")
            
            response = llm_manager.generate_travel_response(query)
            print(f"Response: {response.content}")
            print(f"Model: {response.model}")
        else:
            print("No LLM clients available. Make sure Ollama is running or OpenAI API key is configured.")
            
    except Exception as e:
        print(f"Error: {e}")


def demo_route_optimization():
    """Demo route optimization"""
    print("🗺️ Demo: Route Optimization")
    print("-" * 40)
    
    # Sample places in NYC
    sample_places = [
        {
            "fsq_id": "1",
            "name": "Central Park",
            "location": {"latitude": 40.7829, "longitude": -73.9654},
            "categories": [{"name": "Park"}]
        },
        {
            "fsq_id": "2", 
            "name": "Times Square",
            "location": {"latitude": 40.7580, "longitude": -73.9855},
            "categories": [{"name": "Tourist Attraction"}]
        },
        {
            "fsq_id": "3",
            "name": "Brooklyn Bridge",
            "location": {"latitude": 40.7061, "longitude": -73.9969},
            "categories": [{"name": "Bridge"}]
        },
        {
            "fsq_id": "4",
            "name": "Statue of Liberty",
            "location": {"latitude": 40.6892, "longitude": -74.0445},
            "categories": [{"name": "Monument"}]
        }
    ]
    
    try:
        optimizer = RouteOptimizer()
        
        print("Sample places:")
        for i, place in enumerate(sample_places, 1):
            print(f"{i}. {place['name']}")
        
        print("\nOptimizing route...")
        result = optimizer.optimize_itinerary(sample_places)
        
        print(f"\nOptimized itinerary:")
        for i, place in enumerate(result.places, 1):
            print(f"{i}. {place['name']}")
        
        print(f"\nTotal distance: {result.total_distance/1000:.1f} km")
        print(f"Total duration: {result.total_duration} minutes")
        print(f"Optimization score: {result.optimization_score:.2f}")
        
        if result.recommendations:
            print("\nRecommendations:")
            for rec in result.recommendations:
                print(f"• {rec}")
                
    except Exception as e:
        print(f"Error: {e}")


def demo_weather_integration():
    """Demo weather integration"""
    print("🌤️ Demo: Weather Integration")
    print("-" * 40)
    
    try:
        weather_client = WeatherClient()
        
        if not weather_client.is_available():
            print("Weather API not configured. Add OPENWEATHER_API_KEY to .env file.")
            return
        
        # Get weather for NYC
        lat, lon = 40.7128, -74.0060  # NYC coordinates
        print(f"Getting weather for NYC ({lat}, {lon})...")
        
        weather = weather_client.get_current_weather(lat, lon)
        
        if weather:
            print(f"Temperature: {weather.temperature}°C (feels like {weather.feels_like}°C)")
            print(f"Condition: {weather.condition} - {weather.description}")
            print(f"Humidity: {weather.humidity}%")
            print(f"Wind: {weather.wind_speed} m/s")
            print(f"Good for outdoor activities: {weather.is_good_for_outdoor()}")
            print(f"Recommendation: {weather.get_recommendation()}")
        else:
            print("Could not fetch weather data")
            
    except Exception as e:
        print(f"Error: {e}")


def demo_full_workflow():
    """Demo complete workflow"""
    print("🌍 Demo: Complete WanderWise+ Workflow")
    print("-" * 50)
    
    try:
        # 1. Search for places
        print("1. Searching for places...")
        fs_client = FoursquareClient()
        lat, lon = 40.7580, -73.9855  # Times Square
        places = fs_client.search_nearby(lat, lon, radius=1000, limit=3)
        
        if not places:
            print("No places found. Using sample data.")
            places = [
                Place(
                    fsq_id="demo_1",
                    name="Demo Restaurant",
                    categories=[{"name": "Restaurant"}],
                    location={"latitude": 40.7580, "longitude": -73.9855},
                    rating=8.5
                ),
                Place(
                    fsq_id="demo_2", 
                    name="Demo Museum",
                    categories=[{"name": "Museum"}],
                    location={"latitude": 40.7614, "longitude": -73.9776},
                    rating=9.0
                )
            ]
        
        print(f"Found {len(places)} places")
        
        # 2. Get weather
        print("\n2. Checking weather...")
        weather_client = WeatherClient()
        if weather_client.is_available():
            weather = weather_client.get_current_weather(lat, lon)
            if weather:
                print(f"Weather: {weather.condition}, {weather.temperature}°C")
                print(f"Recommendation: {weather.get_recommendation()}")
        
        # 3. Optimize route
        print("\n3. Optimizing route...")
        optimizer = RouteOptimizer()
        places_dict = [place.__dict__ if hasattr(place, '__dict__') else place for place in places]
        result = optimizer.optimize_itinerary(places_dict)
        
        print("Optimized itinerary:")
        for i, place in enumerate(result.places, 1):
            print(f"{i}. {place.get('name', 'Unknown')}")
        
        # 4. Generate AI recommendations
        print("\n4. Generating AI recommendations...")
        llm_manager = LLMManager()
        available_clients = llm_manager.get_available_clients()
        
        if available_clients:
            query = f"I'm visiting {len(places)} places in NYC. Give me travel tips."
            response = llm_manager.generate_travel_response(query, places_dict)
            print(f"AI Recommendation: {response.content[:200]}...")
        else:
            print("No AI models available")
        
        print("\n✅ Workflow complete!")
        
    except Exception as e:
        print(f"Error in workflow: {e}")


def main():
    """Run all demos"""
    print("🌍 WanderWise+ Demo")
    print("=" * 50)
    print("This demo showcases the core functionality of WanderWise+")
    print()
    
    # Check configuration
    if not os.path.exists(".env"):
        print("⚠️  .env file not found. Some demos may not work.")
        print("Copy .env.example to .env and configure your API keys.")
        print()
    
    demos = [
        ("Foursquare Search", demo_foursquare_search),
        ("LLM Integration", demo_llm_integration),
        ("Route Optimization", demo_route_optimization),
        ("Weather Integration", demo_weather_integration),
        ("Full Workflow", demo_full_workflow)
    ]
    
    for name, demo_func in demos:
        try:
            demo_func()
            print("\n" + "="*50 + "\n")
        except KeyboardInterrupt:
            print("\nDemo interrupted by user")
            break
        except Exception as e:
            print(f"Demo '{name}' failed: {e}")
            print("\n" + "="*50 + "\n")
    
    print("🎉 Demo complete! Ready to run the full application with:")
    print("streamlit run app.py")


if __name__ == "__main__":
    main()
