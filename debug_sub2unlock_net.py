import requests
from bs4 import BeautifulSoup
import json

def debug_sub2unlock_net(url):
    print(f"Debug: Starting bypass for {url}")
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }
    
    try:
        print("Debug: Fetching page...")
        response = requests.get(url, headers=headers)
        print(f"Debug: Status Code: {response.status_code}")
        
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Check for theLinkID
        div = soup.find("div", id="theLinkID")
        if div:
            print(f"Success! Extracted URL from theLinkID: {div.text.strip()}")
            return

        # Check for theGetLink
        div_get = soup.find("div", id="theGetLink")
        if div_get:
            print(f"Success! Extracted URL from theGetLink: {div_get.text.strip()}")
            return
            
        print("Error: Could not find hidden link divs.")

    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    debug_sub2unlock_net("https://sub2unlock.net/KOqu0")
