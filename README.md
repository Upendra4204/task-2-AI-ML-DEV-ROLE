🥗 Recipe Chatbot (Groq + FastAPI)
A simple ChatGPT-like recipe chatbot built with:
- FastAPI (backend)
- Groq API (LLaMA-3.3-70B) (LLM for generating recipes)
- HTML + CSS + JS (frontend, ChatGPT-style interface)
You enter a list of ingredients, and it suggests 3–5 recipes in structured format.
🚀 Features
- Chatbot interface similar to ChatGPT
- Uses Groq’s LLaMA-3.3-70B for fast recipe generation
- Recipes are displayed one by one like a conversation
- Clean UI with white/green theme
📂 Project Structure

project-root/
│── main.py              # FastAPI backend
│── .env                 # Store your Groq API key here
│── requirements.txt      # Python dependencies
│── static/
│    └── index.html       # Frontend (chat interface)

⚙️ Setup Instructions
1. Clone the repo
git clone https://github.com/yourusername/recipe-chatbot.git
cd recipe-chatbot
2. Create and activate virtual environment

# Windows (PowerShell)
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

requirements.txt
----------------
fastapi
uvicorn
python-dotenv
groq

4. Add your Groq API key
Create a file `.env` in the project root:

GROQ_API_KEY=your_groq_api_key_here

You can get your key from: https://console.groq.com/keys
▶️ Run the app
uvicorn main:app --reload
The app will start at: http://127.0.0.1:8000
🧪 Example
Input:

 egg, onion, tomato

Output (in chat):

🍽️ Recipe 1: Tomato Onion Egg Curry
...
🍽️ Recipe 2: Caramelized Onion Frittata
...
🍽️ Recipe 3: Scrambled Eggs with Tomato
...

📂 Google Drive Build / Demo
You can also download the packaged project directly from Google Drive:
👉 Google Drive Link: https://drive.google.com/file/d/144K2x_kTMvArniBY-SEeig0h5QaNumEE/view?usp=sharing
📝 Notes
- Works with Groq’s latest LLaMA-3.3 models
- Recipes are returned in structured JSON, then displayed nicely in chat
- FastAPI handles both the API and serving frontend
📜 License
MIT License © 2025
