#!/usr/bin/env python3
"""
Setup script for DeepSeek AI integration in WanderWise+
"""
import os
import sys

def setup_deepseek_api():
    """Setup DeepSeek API key"""
    print("🤖 WanderWise+ DeepSeek AI Setup")
    print("=" * 40)
    
    print("\n📋 What you need:")
    print("1. DeepSeek API account (https://platform.deepseek.com/)")
    print("2. API key from your DeepSeek dashboard")
    print("3. This will enable AI-powered tourist information for ANY city!")
    
    print("\n🌍 With DeepSeek AI, you'll get:")
    print("✅ Detailed tourist attractions for any city worldwide")
    print("✅ Cultural and historical context")
    print("✅ Insider tips and recommendations")
    print("✅ Best photo spots and visit times")
    print("✅ Local specialties and cultural tips")
    
    # Check if .env file exists
    env_file = ".env"
    if not os.path.exists(env_file):
        print(f"\n❌ Error: {env_file} file not found!")
        print("Please make sure you're running this from the WanderWise+ directory.")
        return False
    
    # Get API key from user
    print("\n🔑 Enter your DeepSeek API key:")
    print("(You can get this from https://platform.deepseek.com/api_keys)")
    
    api_key = input("DeepSeek API Key: ").strip()
    
    if not api_key:
        print("❌ No API key provided. Setup cancelled.")
        return False
    
    if api_key == "your_deepseek_api_key_here":
        print("❌ Please enter your actual API key, not the placeholder.")
        return False
    
    # Update .env file
    try:
        # Read current .env file
        with open(env_file, 'r') as f:
            lines = f.readlines()
        
        # Update the DeepSeek API key line
        updated = False
        for i, line in enumerate(lines):
            if line.startswith('DEEPSEEK_API_KEY='):
                lines[i] = f'DEEPSEEK_API_KEY={api_key}\n'
                updated = True
                break
        
        if not updated:
            # Add the line if it doesn't exist
            lines.append(f'DEEPSEEK_API_KEY={api_key}\n')
        
        # Write back to .env file
        with open(env_file, 'w') as f:
            f.writelines(lines)
        
        print("\n✅ DeepSeek API key successfully configured!")
        print("\n🚀 Next steps:")
        print("1. Restart the WanderWise+ app")
        print("2. Go to the 'Tourist Guide' tab")
        print("3. Enter 'Coimbatore' or any city name")
        print("4. Watch AI generate detailed tourist information!")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error updating .env file: {e}")
        return False


def test_deepseek_connection():
    """Test DeepSeek API connection"""
    print("\n🧪 Testing DeepSeek API connection...")
    
    try:
        # Import after potential .env update
        from utils.deepseek_tourist_service import get_deepseek_tourist_service
        
        service = get_deepseek_tourist_service()
        
        if service.is_enabled():
            print("✅ DeepSeek service is enabled and ready!")
            
            # Test with a simple request
            print("🧠 Testing AI generation with a sample city...")
            attractions = service.get_city_tourist_attractions("Paris", "France")
            
            if attractions:
                print(f"✅ Successfully generated {len(attractions)} attractions!")
                print(f"   Sample: {attractions[0].name} - {attractions[0].specialty[:50]}...")
                return True
            else:
                print("⚠️ API connection works but no attractions generated. Check your API key.")
                return False
        else:
            print("❌ DeepSeek service is not enabled. Check your API key.")
            return False
            
    except Exception as e:
        print(f"❌ Error testing DeepSeek connection: {e}")
        return False


def main():
    """Main setup function"""
    print("🌍 WanderWise+ AI Tourist Guide Setup")
    print("=" * 50)
    
    # Check if API key is already configured
    current_key = os.getenv('DEEPSEEK_API_KEY')
    if current_key and current_key != 'your_deepseek_api_key_here':
        print(f"🔑 DeepSeek API key already configured: {current_key[:8]}...")
        
        choice = input("\nDo you want to update it? (y/n): ").strip().lower()
        if choice != 'y':
            print("Setup cancelled.")
            return
    
    # Setup API key
    if setup_deepseek_api():
        # Test connection
        test_choice = input("\nTest the API connection now? (y/n): ").strip().lower()
        if test_choice == 'y':
            test_deepseek_connection()
        
        print("\n🎉 Setup complete!")
        print("\n📱 To use AI tourist features:")
        print("1. Run: python -m streamlit run app_minimal.py")
        print("2. Go to 'Tourist Guide' tab")
        print("3. Enter any city name (e.g., 'Coimbatore')")
        print("4. Enjoy AI-powered tourist information!")
    else:
        print("\n❌ Setup failed. Please try again.")


if __name__ == "__main__":
    main()
