from dotenv import load_dotenv
import os

# Explicitly provide the path to the .env file in the project root
dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=dotenv_path)

gemini_key = os.getenv('GEMINI_API_KEY')
google_key = os.getenv('GOOGLE_API_KEY')

if gemini_key and google_key:
    print("✅ Environment variables loaded successfully!")
    print(f"✅ GEMINI_API_KEY: {gemini_key[:10]}...")
    print(f"✅ GOOGLE_API_KEY: {google_key[:10]}...")
else:
    print("❌ Error: API keys not found!")
