import json
import re
from curl_cffi import requests

def bypass(url: str) -> str:
    try:
        response = requests.get(url, impersonate="chrome110")
        content = response.text
        
        # Look for the JSON data containing targeturl inside the Next.js script
        # The pattern looks for "targeturl":"..." or \"targeturl\":\"...\"
        # We use a flexible regex to handle both cases
        match = re.search(r'(?:\\"|")targeturl(?:\\"|"):(?:\\"|")(.*?)(?:\\"|")', content)
        if match:
            return match.group(1)
            
    except Exception:
        pass
    return None
