#!/usr/bin/env python3
"""
Test runner for WanderWise+
"""
import sys
import subprocess
import os
from pathlib import Path


def run_tests():
    """Run the test suite"""
    print("🧪 Running WanderWise+ Test Suite")
    print("=" * 50)
    
    # Ensure we're in the right directory
    project_root = Path(__file__).parent
    os.chdir(project_root)
    
    # Check if pytest is installed
    try:
        import pytest
    except ImportError:
        print("❌ pytest not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pytest", "pytest-cov"])
        import pytest
    
    # Run tests with coverage
    test_args = [
        "tests/",
        "-v",
        "--tb=short",
        "--cov=utils",
        "--cov=components",
        "--cov-report=term-missing",
        "--cov-report=html:htmlcov"
    ]
    
    print("Running tests...")
    result = pytest.main(test_args)
    
    if result == 0:
        print("\n✅ All tests passed!")
        print("📊 Coverage report generated in htmlcov/")
    else:
        print("\n❌ Some tests failed!")
        return False
    
    return True


def check_dependencies():
    """Check if all required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    required_packages = [
        "streamlit",
        "requests",
        "pandas",
        "numpy",
        "sentence-transformers",
        "faiss-cpu",
        "folium",
        "bcrypt",
        "loguru"
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace("-", "_"))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    print("\n✅ All dependencies are installed!")
    return True


def check_config():
    """Check configuration"""
    print("⚙️  Checking configuration...")
    
    # Check if .env file exists
    if not os.path.exists(".env"):
        print("⚠️  .env file not found. Copy .env.example to .env and configure your API keys.")
        return False
    
    # Check for required API keys
    from dotenv import load_dotenv
    load_dotenv()
    
    foursquare_key = os.getenv("FOURSQUARE_API_KEY")
    if not foursquare_key or foursquare_key == "your_foursquare_api_key_here":
        print("⚠️  Foursquare API key not configured in .env file")
        return False
    
    print("✅ Configuration looks good!")
    return True


def run_quick_test():
    """Run a quick functionality test"""
    print("🚀 Running quick functionality test...")
    
    try:
        # Test imports
        from utils.foursquare_client import FoursquareClient
        from utils.llm_client import LLMManager
        from utils.semantic_search import SemanticSearchEngine
        
        print("✅ Core modules import successfully")
        
        # Test basic functionality
        llm_manager = LLMManager()
        available_clients = llm_manager.get_available_clients()
        print(f"✅ Available LLM clients: {available_clients}")
        
        # Test Foursquare client initialization
        fs_client = FoursquareClient()
        print("✅ Foursquare client initialized")
        
        print("✅ Quick test passed!")
        return True
        
    except Exception as e:
        print(f"❌ Quick test failed: {e}")
        return False


def main():
    """Main test runner"""
    print("🌍 WanderWise+ Test Runner")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        return 1
    
    # Check configuration
    if not check_config():
        print("⚠️  Configuration issues found. Tests may fail.")
    
    # Run quick test
    if not run_quick_test():
        return 1
    
    # Run full test suite
    if not run_tests():
        return 1
    
    print("\n🎉 All checks passed! WanderWise+ is ready to go!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
