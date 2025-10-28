
# executor.py
import os
import subprocess

def execute_action(action, target):
    """Executes basic system-level actions."""
    try:
        if action == "open":
            print(f"🟢 Opening {target}...")
            os.system(f"start {target}")

        elif action == "close":
            print(f"🔴 Closing {target}...")
            os.system(f"taskkill /im {target}.exe /f")

        elif action == "code":
            print(f"💻 Generating code for: {target}")
            # You could later add logic to open VS Code and paste the code here.
            with open("generated_code.txt", "w", encoding="utf-8") as f:
                f.write(target)
            os.startfile("generated_code.txt")

        elif action == "none":
            print("🤖 No valid action detected.")

        else:
            print(f"⚠️ Unknown action: {action}")

    except Exception as e:
        print("❌ Executor error:", e)

