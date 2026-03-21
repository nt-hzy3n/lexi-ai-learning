import google.generativeai as genai
import os

api_key = "AIzaSyBPbOlSfO4qhGgPVEEslXXgNTQ7CPShKSA"
genai.configure(api_key=api_key)

with open("available_models.txt", "w") as f:
    try:
        models = genai.list_models()
        for m in models:
            if 'generateContent' in m.supported_generation_methods:
                f.write(f"{m.name}\n")
    except Exception as e:
        f.write(f"Error: {e}\n")
