import requests
from bs4 import BeautifulSoup
import json

def debug_sub2unlock(url):
    print(f"Debug: Starting bypass for {url}")
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }
    
    try:
        print("Debug: Fetching page...")
        response = requests.get(url, headers=headers)
        print(f"Debug: Status Code: {response.status_code}")
        
        soup = BeautifulSoup(response.content, 'lxml')
        script = soup.find("script", id="__NEXT_DATA__", type="application/json")
        
        if not script:
            print("Error: __NEXT_DATA__ script not found.")
            return

        print("Debug: Found __NEXT_DATA__ script.")
        data = json.loads(script.string)
        
        try:
            final_url = data['props']['pageProps']['sink']['data']['unlocked_link']
            print(f"Success! Extracted URL: {final_url}")
        except KeyError as e:
            print(f"Error: Key not found in JSON: {e}")
            # print(json.dumps(data, indent=2)) # Uncomment to see full JSON if needed

    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    debug_sub2unlock("https://sub2unlock.com/8RGIY")
