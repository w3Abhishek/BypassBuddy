from curl_cffi import requests
import re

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
            content = response.text
            
            # The URL is hidden in the Next.js Flight data
            # Pattern: "url":"https://..."
            # We look for the specific structure to avoid false positives
            
            # Regex to find the url field inside the link object
            # Matches: \"url\":\"(https?://[^\"]+)\"
            match = re.search(r'\\"url\\":\\"(https?://[^\\"]+)\\"', content)
            
            if match:
                # The URL might be escaped further, but usually in this context it's just the string
                return match.group(1)
                
            # Fallback: Try less specific search if the above fails
            # Sometimes it might be "unlocked_link" or similar in other variants
            match = re.search(r'\\"unlocked_link\\":\\"(https?://[^\\"]+)\\"', content)
            if match:
                return match.group(1)

            return None
            
    except Exception:
        return None
