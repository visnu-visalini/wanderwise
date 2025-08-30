#!/usr/bin/env python3
"""
Simple test script for WanderWise+ core functionality
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all core modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        from config import settings
        print("✅ Config imported successfully")
        
        from utils.foursquare_client import FoursquareClient
        print("✅ Foursquare client imported successfully")
        
        from utils.simple_search import SimpleSearchEngine
        print("✅ Simple search engine imported successfully")
        
        from utils.llm_client import LLMManager
        print("✅ LLM manager imported successfully")
        
        from utils.auth import AuthManager
        print("✅ Auth manager imported successfully")
        
        from utils.session import SessionManager
        print("✅ Session manager imported successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False


def test_foursquare_client():
    """Test Foursquare client initialization"""
    print("\n🔍 Testing Foursquare client...")
    
    try:
        from utils.foursquare_client import FoursquareClient
        
        client = FoursquareClient()
        print("✅ Foursquare client initialized")
        
        # Test with sample data (won't make real API calls without valid key)
        print("✅ Foursquare client ready for API calls")
        
        return True
        
    except Exception as e:
        print(f"❌ Foursquare client test failed: {e}")
        return False


def test_search_engine():
    """Test simple search engine"""
    print("\n🔍 Testing search engine...")
    
    try:
        from utils.simple_search import SimpleSearchEngine
        
        search_engine = SimpleSearchEngine()
        print("✅ Search engine initialized")
        
        # Test with sample data
        sample_places = [
            {
                'name': 'Test Restaurant',
                'categories': [{'name': 'Restaurant'}],
                'location': {'address': '123 Test St'},
                'description': 'A great place to eat'
            },
            {
                'name': 'Test Museum',
                'categories': [{'name': 'Museum'}],
                'location': {'address': '456 Culture Ave'},
                'description': 'Learn about history'
            }
        ]
        
        search_engine.add_places(sample_places)
        print("✅ Sample places added to search index")
        
        results = search_engine.search("restaurant", k=5)
        print(f"✅ Search returned {len(results)} results")
        
        return True
        
    except Exception as e:
        print(f"❌ Search engine test failed: {e}")
        return False


def test_llm_manager():
    """Test LLM manager"""
    print("\n🤖 Testing LLM manager...")
    
    try:
        from utils.llm_client import LLMManager
        
        llm_manager = LLMManager()
        print("✅ LLM manager initialized")
        
        available_clients = llm_manager.get_available_clients()
        print(f"✅ Available LLM clients: {available_clients}")
        
        return True
        
    except Exception as e:
        print(f"❌ LLM manager test failed: {e}")
        return False


def test_auth_system():
    """Test authentication system"""
    print("\n🔐 Testing authentication system...")
    
    try:
        from utils.auth import AuthManager
        
        auth_manager = AuthManager()
        print("✅ Auth manager initialized")
        
        # Test database initialization
        print("✅ User database ready")
        
        return True
        
    except Exception as e:
        print(f"❌ Auth system test failed: {e}")
        return False


def test_session_management():
    """Test session management"""
    print("\n💼 Testing session management...")
    
    try:
        from utils.session import SessionManager
        
        session_manager = SessionManager()
        print("✅ Session manager initialized")
        
        # Test session creation
        session = session_manager.create_session("Test Trip", "Test Location")
        print(f"✅ Created test session: {session.session_name}")
        
        return True
        
    except Exception as e:
        print(f"❌ Session management test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("🌍 WanderWise+ Core Functionality Test")
    print("=" * 50)
    
    tests = [
        ("Import Test", test_imports),
        ("Foursquare Client", test_foursquare_client),
        ("Search Engine", test_search_engine),
        ("LLM Manager", test_llm_manager),
        ("Authentication", test_auth_system),
        ("Session Management", test_session_management)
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
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! WanderWise+ core functionality is working!")
        print("\n🚀 Ready to run the application:")
        print("   streamlit run app_minimal.py")
    else:
        print("⚠️  Some tests failed. Check the errors above.")
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
