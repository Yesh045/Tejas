import os
from dotenv import load_dotenv
from voice import listen, speak
from brain import ask_brain
from executor import execute_action
from memory import init_memory, remember, recall
from system_status import get_status
from skills.coding_mode import start_coding_mode
from skills.web_search import web_search

# Initialize memory + env
load_dotenv()
init_memory()

speak("Tejas online. How can I help you today?")

while True:
    command = listen()
    if not command:
        continue

    if "stop" in command or "shutdown" in command or "exit" in command:
        speak("Shutting down. Goodbye, sir.")
        break

    # 🔹 Local skill shortcuts (fast)
    elif "coding mode" in command:
        response = start_coding_mode()
        speak(response)
        continue

    elif "status" in command or "system" in command:
        speak(get_status())
        continue

    elif "remember" in command:
        try:
            topic = command.split("remember")[-1].strip()
            speak("What should I remember about " + topic + "?")
            info = listen()
            if info:
                remember(topic, info)
                speak(f"I'll remember that {topic} is {info}.")
        except Exception as e:
            speak("Sorry, I couldn't save that.")
        continue

    elif "recall" in command or "what do you know" in command:
        topic = command.replace("recall", "").replace("what do you know about", "").strip()
        memories = recall(topic)
        if memories:
            speak(f"Here’s what I remember about {topic}: " + "; ".join(memories))
        else:
            speak(f"I don’t recall anything about {topic}.")
        continue

    elif "search" in command:
        query = command.replace("search", "").strip()
        result = web_search(query)
        speak(result)
        continue

    # 🧩 Ask Gemini for reasoning
    ai_result = ask_brain(command)
    print("🧩 AI Result:", ai_result)

    if ai_result.get("action") == "open" or ai_result.get("action") == "close":
        response = execute_action(ai_result["action"], ai_result["target"])
        speak(f"Executing {ai_result['action']} {ai_result['target']}")
        print(response)
    else:
        speak(ai_result.get("response", "Sorry, I didn’t understand that."))
