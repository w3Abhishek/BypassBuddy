import json
from urllib.parse import urlparse
from curl_cffi import requests
from bs4 import BeautifulSoup
import time

def debug_bypass(url: str):
    print(f"Debug: Starting bypass for {url}")
    try:
        parsed_url = urlparse(url)
        slug = parsed_url.path.strip("/")
        print(f"Debug: Slug extracted: {slug}")
        
        with requests.Session() as session:
            session.headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
                "Accept-Language": "en-US,en;q=0.9",
            }

            print("Debug: Fetching initial page...")
            response = session.get(url, impersonate="chrome110")
            print(f"Debug: Page fetch status: {response.status_code}")
            print(f"Debug: Cookies after page load: {session.cookies}")

            soup = BeautifulSoup(response.content, 'lxml')
            script = soup.find("script", id="ng-state")
            if not script:
                print("Error: 'ng-state' script tag not found.")
                return
                
            data = json.loads(script.string)
            # print(f"Debug: Extracted JSON data keys: {list(data.keys())}")
            
            unlock_token = None
            for key, value in data.items():
                if isinstance(value, dict) and "b" in value:
                    b_data = value["b"]
                    if isinstance(b_data, dict) and "unlock_token" in b_data:
                        unlock_token = b_data["unlock_token"]
                        print(f"Debug: Found unlock_token in key '{key}'")
                        break
            
            if not unlock_token:
                print("Error: unlock_token not found in JSON data.")
                return
            
            print(f"Debug: Unlock Token: {unlock_token[:20]}...")
            
            print("Debug: Waiting 5 seconds...")
            time.sleep(5)

            api_url = f"https://api.rekonise.com/social-unlocks/{slug}/unlock?token={unlock_token}"
            print(f"Debug: API URL: {api_url}")
            
            # Simulate direct browser navigation (Safari)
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
            
            print("Debug: Calling API (Safari Simulation) with retries...")
            
            for attempt in range(3):
                print(f"Debug: Attempt {attempt + 1}/3")
                api_response = session.get(api_url, headers=api_headers, impersonate="safari15_5")
                print(f"Debug: API Response Status: {api_response.status_code}")
                print(f"Debug: API Response Content: {api_response.text}")
                
                if api_response.status_code == 200:
                    api_data = api_response.json()
                    print(f"Success! Resolved URL: {api_data.get('url')}")
                    return
                
                time.sleep(1)
            
            print("Failed to resolve URL after 3 attempts.")

    except Exception as e:
        print(f"Exception occurred: {e}")

if __name__ == "__main__":
    debug_bypass("https://rekonise.com/yo-vtqo5")
