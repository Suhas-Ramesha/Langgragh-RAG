"""
Script to check available Google Gemini models for your API key.
Run this to see which models are available.

Usage:
    python check_models.py
"""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("GOOGLE_API_KEY")
if not api_key:
    print("ERROR: GOOGLE_API_KEY not found in .env file")
    print("Please create a .env file in the Backend directory with:")
    print("GOOGLE_API_KEY=your_api_key_here")
    exit(1)

print("\n=== Fetching Available Google Gemini Models ===\n")

# Method 1: Using REST API directly
try:
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        models = data.get("models", [])
        
        if models:
            print(f"Found {len(models)} available models:\n")
            for model in models:
                name = model.get("name", "N/A")
                display_name = model.get("displayName", "N/A")
                description = model.get("description", "N/A")
                supported_methods = model.get("supportedGenerationMethods", [])
                
                # Extract just the model identifier (e.g., "gemini-pro" from "models/gemini-pro")
                model_id = name.replace("models/", "") if name.startswith("models/") else name
                
                print(f"Model ID: {model_id}")
                print(f"Full Name: {name}")
                print(f"Display Name: {display_name}")
                if description:
                    print(f"Description: {description[:100]}...")
                if supported_methods:
                    print(f"Supported Methods: {', '.join(supported_methods)}")
                print("-" * 60)
        else:
            print("No models found in response.")
    else:
        print(f"Error: HTTP {response.status_code}")
        print(f"Response: {response.text}")
        raise Exception(f"API request failed with status {response.status_code}")
        
except Exception as e:
    print(f"Error using REST API: {e}")
    print("\nTrying alternative method (testing common model names)...")
    
    # Method 2: Test common model names with langchain
    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
        
        test_models = [
            "gemini-pro",
            "gemini-1.5-pro",
            "gemini-1.5-flash",
            "gemini-1.5-pro-latest",
            "gemini-1.5-flash-latest"
        ]
        
        print("\nTesting common model names:")
        working_models = []
        
        for model_name in test_models:
            try:
                llm = ChatGoogleGenerativeAI(model=model_name, temperature=0)
                # Try a simple invoke (with timeout to avoid hanging)
                response = llm.invoke("Hi")
                print(f"✓ {model_name} - WORKS")
                working_models.append(model_name)
            except Exception as err:
                error_msg = str(err)
                if "404" in error_msg or "not found" in error_msg.lower():
                    print(f"✗ {model_name} - NOT FOUND")
                else:
                    print(f"✗ {model_name} - ERROR: {error_msg[:80]}")
        
        if working_models:
            print(f"\n✓ Working models: {', '.join(working_models)}")
        else:
            print("\n✗ No working models found. Check your API key and permissions.")
            
    except ImportError:
        print("langchain_google_genai not available. Install it with:")
        print("pip install langchain-google-genai")
    except Exception as e2:
        print(f"Alternative method also failed: {e2}")

print("\n" + "="*60)
print("To use a model, update LLM_MODEL_NAME in charbot.py")
print("="*60)

