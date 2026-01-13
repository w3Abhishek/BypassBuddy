from curl_cffi import requests
from bs4 import BeautifulSoup

def bypass(url: str) -> str:
    try:
        response = requests.get(url, impersonate="chrome110")
        soup = BeautifulSoup(response.content, 'lxml')
        skip_span = soup.find("span", id="showSkip")
        if skip_span:
            link = skip_span.find("a")
            if link and link.get("href"):
                return link.get("href")
    except Exception:
        pass
    return None
