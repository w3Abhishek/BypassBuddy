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

            # requests follows redirects by default
            response = session.get(url, impersonate="chrome120")
            
            # If the URL changed, it means we were redirected
            if response.url != url:
                return response.url
            
            # Fallback: Check for preview page (like v.gd)
            soup = BeautifulSoup(response.content, 'lxml')
            link = soup.find("a", class_="biglink")
            if link and link.get("href"):
                return link["href"]
                
            return None
            
    except Exception:
        return None
