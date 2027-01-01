import json
import os
from dotenv import load_dotenv
from google import genai
from prompts import personas

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash-lite"
persona="tutor"
FILE = f"chat_history_{persona}.json"


def load_history():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save_history(saved):
    with open(FILE, "w") as f:
        json.dump(saved, f, indent=2)


saved = load_history()
history = [{"role": m["role"], "parts": [{"text": m["text"]}]} for m in saved]
chat = client.chats.create(model=MODEL, history=history,config={"system_instruction":personas[persona]},)


def get_reply(message):
    try:
        response = chat.send_message(message)
    except Exception as e:
        print("Error:", e)
        return "error"

    saved.append({"role": "user", "text": message})
    saved.append({"role": "model", "text": response.text})
    save_history(saved)
    return response.text


if __name__ == "__main__":
    while True:
        content = input("You: ")
        if content == "stop":
            break
        reply = get_reply(content)
        print("Bot:", reply if reply else "Server error. Try again.")