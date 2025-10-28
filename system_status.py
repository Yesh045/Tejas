import psutil
import requests

def get_status():
    battery = psutil.sensors_battery()
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent

    try:
        requests.get("https://www.google.com", timeout=3)
        internet = "connected"
    except requests.ConnectionError:
        internet = "disconnected"

    return f"CPU: {cpu}% | RAM: {ram}% | Battery: {battery.percent if battery else 'N/A'}% | Internet: {internet}"
