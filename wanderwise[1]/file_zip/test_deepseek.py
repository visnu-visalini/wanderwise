#!/usr/bin/env python3
"""
Quick test script to verify DeepSeek API is working
"""

import os
from dotenv import load_dotenv
from utils.deepseek_tourist_service import get_deepseek_tourist_service

def test_deepseek():
    """Test DeepSeek API directly"""
    load_dotenv()
    
    print("Testing DeepSeek API...")
    
    service = get_deepseek_tourist_service()
    
    print(f"DeepSeek enabled: {service.is_enabled()}")
    print(f"API Key: {service.api_key[:10] if service.api_key else 'None'}...")
    
    if service.is_enabled():
        print("\nTesting Coimbatore attractions...")
        try:
            attractions = service.get_city_tourist_attractions("Coimbatore")
            print(f"Got {len(attractions)} attractions")
            
            if attractions:
                print("\nFirst attraction:")
                first = attractions[0]
                print(f"Name: {first.name}")
                print(f"Category: {first.category}")
                print(f"Description: {first.description[:100]}...")
            else:
                print("No attractions returned")
                
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("DeepSeek not enabled")

if __name__ == "__main__":
    test_deepseek()
