import requests

def debug_tinyurl(url):
    print(f"Debug: Starting bypass for {url}")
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
            print("Error: No redirect occurred.")

    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    debug_tinyurl("https://tinyurl.com/yck4s5dz")
