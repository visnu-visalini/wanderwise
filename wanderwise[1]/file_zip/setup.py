#!/usr/bin/env python3
"""
Setup script for WanderWise+
"""
import os
import sys
import subprocess
import shutil
from pathlib import Path


def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 10):
        print("❌ Python 3.10 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True


def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False


def setup_environment():
    """Set up environment configuration"""
    print("⚙️  Setting up environment...")
    
    # Copy .env.example to .env if it doesn't exist
    if not os.path.exists(".env"):
        if os.path.exists(".env.example"):
            shutil.copy(".env.example", ".env")
            print("✅ Created .env file from template")
            print("⚠️  Please edit .env file and add your API keys")
        else:
            print("❌ .env.example not found")
            return False
    else:
        print("✅ .env file already exists")
    
    # Create necessary directories
    directories = ["data", "logs", "data/cache", "data/exports", "data/uploads"]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    print("✅ Created necessary directories")
    return True


def check_ollama():
    """Check if Ollama is installed and running"""
    print("🤖 Checking Ollama installation...")
    
    try:
        # Check if ollama command exists
        result = subprocess.run(["ollama", "--version"], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print("✅ Ollama is installed")
            
            # Check if Ollama is running
            try:
                import requests
                response = requests.get("http://localhost:11434/api/tags", timeout=5)
                if response.status_code == 200:
                    print("✅ Ollama is running")
                    
                    # Check if a model is available
                    models = response.json().get("models", [])
                    if models:
                        print(f"✅ Available models: {[m['name'] for m in models]}")
                    else:
                        print("⚠️  No models found. Run: ollama pull llama3")
                else:
                    print("⚠️  Ollama is not running. Start it with: ollama serve")
            except:
                print("⚠️  Ollama is not running. Start it with: ollama serve")
        else:
            print("⚠️  Ollama not found. Install from: https://ollama.ai/")
            
    except FileNotFoundError:
        print("⚠️  Ollama not found. Install from: https://ollama.ai/")
    except subprocess.TimeoutExpired:
        print("⚠️  Ollama command timed out")


def verify_api_keys():
    """Verify API key configuration"""
    print("🔑 Checking API key configuration...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    # Check Foursquare API key
    foursquare_key = os.getenv("FOURSQUARE_API_KEY")
    if foursquare_key and foursquare_key != "your_foursquare_api_key_here":
        print("✅ Foursquare API key configured")
    else:
        print("❌ Foursquare API key not configured")
        print("   Get your key from: https://developer.foursquare.com/")
        return False
    
    # Check optional API keys
    openweather_key = os.getenv("OPENWEATHER_API_KEY")
    if openweather_key and openweather_key != "your_openweather_api_key_here":
        print("✅ OpenWeatherMap API key configured")
    else:
        print("⚠️  OpenWeatherMap API key not configured (optional)")
    
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key and openai_key != "your_openai_api_key_here":
        print("✅ OpenAI API key configured")
    else:
        print("⚠️  OpenAI API key not configured (optional)")
    
    return True


def run_quick_test():
    """Run a quick test to verify setup"""
    print("🧪 Running quick setup test...")
    
    try:
        # Test imports
        from utils.foursquare_client import FoursquareClient
        from utils.llm_client import LLMManager
        from config import settings
        
        # Test Foursquare client
        fs_client = FoursquareClient()
        print("✅ Foursquare client initialized")
        
        # Test LLM manager
        llm_manager = LLMManager()
        available_clients = llm_manager.get_available_clients()
        print(f"✅ LLM clients available: {available_clients}")
        
        print("✅ Quick test passed!")
        return True
        
    except Exception as e:
        print(f"❌ Quick test failed: {e}")
        return False


def main():
    """Main setup function"""
    print("🌍 WanderWise+ Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return 1
    
    # Install dependencies
    if not install_dependencies():
        return 1
    
    # Setup environment
    if not setup_environment():
        return 1
    
    # Check Ollama
    check_ollama()
    
    # Verify API keys
    if not verify_api_keys():
        print("\n⚠️  Setup incomplete. Please configure your API keys in .env file.")
        return 1
    
    # Run quick test
    if not run_quick_test():
        return 1
    
    print("\n🎉 Setup complete!")
    print("\nNext steps:")
    print("1. Make sure Ollama is running: ollama serve")
    print("2. Pull a model: ollama pull llama3")
    print("3. Run the application: streamlit run app.py")
    print("4. Or run the demo: python demo.py")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
