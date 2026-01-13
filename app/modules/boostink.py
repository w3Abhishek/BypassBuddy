from curl_cffi import requests
from bs4 import BeautifulSoup
import base64

def bypass(url: str) -> str:
    try:
        response = requests.get(url, impersonate="chrome110")
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Strategy 1: Look for script with specific attribute
        script = soup.find("script", attrs={"bufpsvdhmjybvgfncqfa": True})
        if script:
            encoded_url = script.get("bufpsvdhmjybvgfncqfa")
            if encoded_url:
                return base64.b64decode(encoded_url).decode('utf-8')

        # Strategy 2: Look for the specific structure mentioned by user
        # <div class="all_steps"> <a class="step_block" href="...">
        all_steps = soup.find("div", class_="all_steps")
        if all_steps:
            link = all_steps.find("a", class_="step_block")
            if link and link.get("href"):
                return link.get("href")
                
        # Fallback or alternative strategies could be added here if needed
        
    except Exception:
        pass
    return None
