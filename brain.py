# brain.py (Improved)
import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.0-flash-lite")

def ask_brain(prompt):
    """
    Converts user input into a JSON command.
    Example:
    User: open chrome
    → {"action": "open", "target": "chrome"}
    """
    try:
        system_prompt = (
            "You are Tejas, a system assistant. "
            "Convert the user's command into a JSON object with two keys: 'action' and 'target'.\n"
            "Allowed actions: 'open', 'close', 'code', or 'none'.\n"
            "Examples:\n"
            "- 'Open Chrome' -> {\"action\": \"open\", \"target\": \"chrome\"}\n"
            "- 'Close Notepad' -> {\"action\": \"close\", \"target\": \"notepad\"}\n"
            "- 'Write Python code for factorial' -> {\"action\": \"code\", \"target\": \"factorial python\"}\n"
            "If unclear, respond exactly with {\"action\": \"none\", \"target\": \"\"}.\n"
            f"User: {prompt}\n"
            "Return only the JSON object — no extra words, no explanations."
        )

        response = model.generate_content(system_prompt)
        output = response.text.strip()

        # Ensure we only extract JSON from output
        json_str = output[output.find("{"):output.rfind("}")+1]
        return json.loads(json_str)
    except Exception as e:
        print("⚠️ Brain error:", e)
        return {"action": "none", "target": ""}
