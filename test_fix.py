import google.generativeai as genai
import streamlit as st
import os

# Mock streamlit secrets for the script
class MockSecrets:
    def __getitem__(self, key):
        if key == "GENAI_API_KEY":
            return "AIzaSyBPbOlSfO4qhGgPVEEslXXgNTQ7CPShKSA"
        raise KeyError(key)

st.secrets = MockSecrets()

# Redefine the function here or import it
def configure_ai():
    try:
        api_key = st.secrets["GENAI_API_KEY"]
        genai.configure(api_key=api_key)
        models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        print(f"DEBUG: Found {len(models)} models")
        for m in models:
            if 'gemini-1.5-flash' in m:
                print(f"DEBUG: Selected {m}")
                return genai.GenerativeModel(m)
        for m in models:
            if 'flash' in m.lower():
                print(f"DEBUG: Selected {m} as fallback flash")
                return genai.GenerativeModel(m)
        if models:
            print(f"DEBUG: Selected {models[0]} as final fallback")
            return genai.GenerativeModel(models[0])
        return None
    except Exception as e:
        print(f"DEBUG: Error: {e}")
        return None

model = configure_ai()
if model:
    try:
        res = model.generate_content("Say hello")
        print(f"SUCCESS: {res.text}")
    except Exception as e:
        print(f"FAILURE: {e}")
else:
    print("FAILURE: No model configured")
