import json
from urllib.parse import urlparse
from curl_cffi import requests
from bs4 import BeautifulSoup
import time

def bypass(url: str) -> str:
    try:
        # Extract slug from URL
        # URL format: https://rekonise.com/slug
        parsed_url = urlparse(url)
        slug = parsed_url.path.strip("/")
        
        # Use a session to persist cookies between requests
        with requests.Session() as session:
            # Set common headers
            session.headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
                "Accept-Language": "en-US,en;q=0.9",
            }

            # 1. Get the page to extract the token
            response = session.get(url, impersonate="chrome110")
            soup = BeautifulSoup(response.content, 'lxml')
            
            # Find the script tag with id="ng-state"
            script = soup.find("script", id="ng-state")
            if not script:
                return None
                
            data = json.loads(script.string)
            
            # 2. Find the dynamic key containing "unlock_token"
            # Structure: {"537950971": {"b": {..., "unlock_token": "..."}}}
            unlock_token = None
            for key, value in data.items():
                if isinstance(value, dict) and "b" in value:
                    b_data = value["b"]
                    if isinstance(b_data, dict) and "unlock_token" in b_data:
                        unlock_token = b_data["unlock_token"]
                        break
            
            if not unlock_token:
                return None
            
            # Wait 5 seconds as suggested by user
            time.sleep(5)

            # 3. Call the API to unlock (Retry 3 times)
            api_url = f"https://api.rekonise.com/social-unlocks/{slug}/unlock?token={unlock_token}"
            
            # Update headers for API call (Safari Simulation)
            api_headers = {
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.5 Safari/605.1.15",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
                "Upgrade-Insecure-Requests": "1",
                "Sec-Fetch-Dest": "document",
                "Sec-Fetch-Mode": "navigate",
                "Sec-Fetch-Site": "none",
                "Sec-Fetch-User": "?1",
            }
            
            for attempt in range(3):
                try:
                    # Use safari15_5 as verified in debug script
                    api_response = session.get(api_url, headers=api_headers, impersonate="safari15_5")
                    if api_response.status_code == 200:
                        api_data = api_response.json()
                        return api_data.get("url")
                    time.sleep(1) # Small delay between retries
                except Exception:
                    pass
            
            # Fallback: Return the API URL so the user can open it in their browser
            return api_url
            
    except Exception:
        # If we have the token but the request failed, still try to return API URL
        if 'api_url' in locals():
            return api_url
        pass
    return None
