import requests
from bs4 import BeautifulSoup

def debug_url(url, name):
    print(f"\nDebug: Starting bypass for {name} ({url})")
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }
    
    try:
        print("Debug: Fetching page...")
        # requests follows redirects by default
        response = requests.get(url, headers=headers, timeout=10)
        print(f"Debug: Status Code: {response.status_code}")
        print(f"Debug: Final URL: {response.url}")
        
        if response.url != url:
            print(f"Success! Redirected to: {response.url}")
        else:
            print("Debug: No redirect. Checking for preview page content...")
            soup = BeautifulSoup(response.content, 'lxml')
            
            # Check for v.gd/is.gd style biglink
            link = soup.find("a", class_="biglink")
            if link and link.get("href"):
                print(f"Success! Extracted URL from biglink: {link['href']}")
                return

            print("Error: No redirect and no known preview link found.")

    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    debug_url("https://is.gd/Vz3bvA", "is.gd")
    debug_url("http://bit.ly/3NKe5D9", "bit.ly")
