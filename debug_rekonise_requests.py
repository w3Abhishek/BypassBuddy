import json
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup
import time

def debug_bypass(url: str):
    print(f"Debug: Starting bypass for {url} (Standard Requests)")
    try:
        parsed_url = urlparse(url)
        slug = parsed_url.path.strip("/")
        
        with requests.Session() as session:
            session.headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
                "Accept-Language": "en-US,en;q=0.9",
            }

            print("Debug: Fetching initial page...")
            response = session.get(url)
            print(f"Debug: Page fetch status: {response.status_code}")
            print(f"Debug: Cookies after page load: {session.cookies.get_dict()}")

            soup = BeautifulSoup(response.content, 'lxml')
            script = soup.find("script", id="ng-state")
            if not script:
                print("Error: 'ng-state' script tag not found.")
                return
                
            data = json.loads(script.string)
            
            unlock_token = None
            for key, value in data.items():
                if isinstance(value, dict) and "b" in value:
                    b_data = value["b"]
                    if isinstance(b_data, dict) and "unlock_token" in b_data:
                        unlock_token = b_data["unlock_token"]
                        break
            
            if not unlock_token:
                print("Error: unlock_token not found.")
                return
            
            print(f"Debug: Unlock Token: {unlock_token[:20]}...")

            api_url = f"https://api.rekonise.com/social-unlocks/{slug}/unlock?token={unlock_token}"
            print(f"Debug: API URL: {api_url}")
            
            # Simulate direct navigation headers
            api_headers = {
                "Upgrade-Insecure-Requests": "1",
                "Sec-Fetch-Dest": "document",
                "Sec-Fetch-Mode": "navigate",
                "Sec-Fetch-Site": "none",
                "Sec-Fetch-User": "?1",
            }
            
            print("Debug: Calling API...")
            api_response = session.get(api_url, headers=api_headers)
            print(f"Debug: API Response Status: {api_response.status_code}")
            print(f"Debug: API Response Content: {api_response.text}")
            
            if api_response.status_code == 200:
                api_data = api_response.json()
                print(f"Success! Resolved URL: {api_data.get('url')}")
            else:
                print("Failed to resolve URL.")

    except Exception as e:
        print(f"Exception occurred: {e}")

if __name__ == "__main__":
    debug_bypass("https://rekonise.com/yo-vtqo5")
