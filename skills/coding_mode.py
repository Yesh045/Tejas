import os
import subprocess

def start_coding_mode():
    apps = ["code", "cmd", "chrome"]
    for app in apps:
        try:
            subprocess.Popen(app)
        except Exception:
            pass
    return "Coding mode activated — VS Code, terminal, and Chrome opened!"
