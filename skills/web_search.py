import requests
from bs4 import BeautifulSoup

def web_search(query):
    url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")
    result = soup.select_one("div.BNeawe").text
    return result
