import json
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
            
            # Find the script tag with id="__NEXT_DATA__"
            script = soup.find("script", id="__NEXT_DATA__", type="application/json")
            if not script:
                return None
            
            data = json.loads(script.string)
            
            # Extract final URL from ['props']['pageProps']['sink']['data']['unlocked_link']
            try:
                final_url = data['props']['pageProps']['sink']['data']['unlocked_link']
                return final_url
            except (KeyError, TypeError):
                return None
            
    except Exception:
        return None
