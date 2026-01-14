import requests
from bs4 import BeautifulSoup

def debug_vgd(url):
    print(f"Debug: Starting bypass for {url}")
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }
    
    try:
        print("Debug: Fetching page...")
        response = requests.get(url, headers=headers)
        print(f"Debug: Status Code: {response.status_code}")
        
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Check for biglink
        link = soup.find("a", class_="biglink")
        if link and link.get("href"):
            print(f"Success! Extracted URL: {link['href']}")
            return
            
        print("Error: Could not find biglink anchor.")

    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    debug_vgd("https://v.gd/79UISc")
