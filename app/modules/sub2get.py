from curl_cffi import requests
from bs4 import BeautifulSoup

def bypass(url: str) -> str:
    try:
        response = requests.get(url, impersonate="chrome110")
        soup = BeautifulSoup(response.content, 'lxml')
        link = soup.find("a", id="updateHiddenUnlocks")
        if link and link.get("href"):
            return link.get("href")
    except Exception:
        pass
    return None
