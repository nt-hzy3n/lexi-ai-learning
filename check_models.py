import google.generativeai as genai
import streamlit as st
import os

api_key = "AIzaSyBPbOlSfO4qhGgPVEEslXXgNTQ7CPShKSA"
genai.configure(api_key=api_key)

print("--- AVAILABLE MODELS ---")
try:
    models = genai.list_models()
    for m in models:
        # Check for model name and supported methods
        if 'generateContent' in m.supported_generation_methods:
            print(f"ID: {m.name}")
except Exception as e:
    print(f"Error: {e}")
