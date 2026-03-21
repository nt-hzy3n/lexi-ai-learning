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

def test_model(model_name):
    print(f"--- Testing {model_name} ---")
    try:
        genai.configure(api_key=st.secrets["GENAI_API_KEY"])
        model = genai.GenerativeModel(model_name)
        res = model.generate_content("Say hi")
        print(f"SUCCESS: {res.text}")
        return True
    except Exception as e:
        print(f"FAILURE: {e}")
        return False

# List of candidates based on available_models.txt
candidates = [
    "models/gemini-2.0-flash",
    "models/gemini-flash-latest",
    "models/gemini-2.0-flash-lite-001",
    "models/gemini-2.5-flash"
]

for c in candidates:
    if test_model(c):
        print(f"WINNER: {c}")
        break
