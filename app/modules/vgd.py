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
            
            # v.gd might return the preview page (200) or redirect directly if cookies are set (though we expect preview page here)
            if response.status_code != 200:
                return None

            soup = BeautifulSoup(response.content, 'lxml')
            
            # Extract final URL from <a class="biglink">
            # Based on user provided HTML: <a href="https://billu.fun" class="biglink">https://billu.fun</a>
            link = soup.find("a", class_="biglink")
            if link and link.get("href"):
                return link["href"]
                
            return None
            
    except Exception:
        return None
