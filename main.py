import os
import re
import json
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("Missing GROQ_API_KEY in .env")

client = Groq(api_key=groq_api_key)

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def serve_index():
    return FileResponse("static/index.html")

@app.get("/chat")
def chat(ingredients: str):
    prompt = f"""
    You are a recipe assistant. 
    Based on these ingredients: {ingredients}, suggest between 3 to 5 different recipes.
    Return ONLY valid JSON (no text outside JSON, no markdown). 

    JSON structure:

    {{
      "recipes": [
        {{
          "title": "Recipe Title",
          "servings": "X",
          "ingredients": ["item1", "item2"],
          "instructions": ["step 1", "step 2"]
        }},
        {{
          "title": "Another Recipe",
          "servings": "Y",
          "ingredients": ["itemA", "itemB"],
          "instructions": ["step 1", "step 2"]
        }}
      ]
    }}
    """

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=800,
        temperature=0.7
    )

    raw_response = completion.choices[0].message.content.strip()

    # ✅ Clean unwanted markdown fences
    if raw_response.startswith("```"):
        raw_response = re.sub(r"```[a-zA-Z]*", "", raw_response)
        raw_response = raw_response.strip("`").strip()

    # ✅ Parse JSON safely
    try:
        recipes_data = json.loads(raw_response)
    except json.JSONDecodeError:
        recipes_data = {
            "recipes": [
                {
                    "title": "Recipe",
                    "servings": "N/A",
                    "ingredients": [],
                    "instructions": [raw_response]
                }
            ]
        }

    return recipes_data
