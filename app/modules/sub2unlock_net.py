from curl_cffi import requests
from bs4 import BeautifulSoup

def bypass(url: str) -> str:
    try:
        # Use a session to persist cookies
        with requests.Session() as session:
            session.headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
                "Accept-Language": "en-US,en;q=0.9",
            }

            response = session.get(url, impersonate="chrome120")
            
            if response.status_code != 200:
                return None

            soup = BeautifulSoup(response.content, 'lxml')
            
            # Extract final URL from <div id="theLinkID">
            # Based on user provided HTML: <div id="theLinkID" style="display: none">...</div>
            div = soup.find("div", id="theLinkID")
            if div:
                return div.text.strip()
            
            # Fallback: check "theGetLink" div which also appeared in the source
            div_get = soup.find("div", id="theGetLink")
            if div_get:
                return div_get.text.strip()
                
            return None
            
    except Exception:
        return None
