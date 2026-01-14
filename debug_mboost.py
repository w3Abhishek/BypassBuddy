import re
from curl_cffi import requests

# User provided HTML snippet (simulated)
USER_HTML = r'''
<script>self.__next_f.push([1,"12:I[5502,[\"972\",\"static/chunks/972-a9cb4f80eddd6433.js\",\"221\",\"static/chunks/221-cfd69ba8fd0eb890.js\",\"977\",\"static/chunks/app/%5Bpageid%5D/page-69bd26e94301898e.js\"],\"default\"]\n13:I[7634,[\"972\",\"static/chunks/972-a9cb4f80eddd6433.js\",\"221\",\"static/chunks/221-cfd69ba8fd0eb890.js\",\"977\",\"static/chunks/app/%5Bpageid%5D/page-69bd26e94301898e.js\"],\"default\"]\n9:[\"$\",\"div\",null,{\"id\":\"stepid\",\"className\":\"padding\",\"children\":[[\"$\",\"div\",null,{\"className\":\"content round gapChildren\",\"children\":[[\"$\",\"$L12\",null,{\"data\":{\"_id\":54835,\"steps\":[{\"target\":\"https://instagram.com/justin\",\"instruction\":\"Follow\"}],\"minutesAvailable\":15,\"rewardType\":\"link\",\"targeturl\":\"https://google.com/\",\"uid\":\"6967722a434a4915b3708064\",\"__v\":0,\"views\":3,\"adsenseViable\":false,\"MBId\":\"MpEb2rSVWU3GgDqhLetbf7IKGFDadrxI\",\"pageid\":\"fdW\"},\"error\":\"\"}],false,[\"$\",\"div\",null,{\"className\":\"horizontal-padding\",\"children\":[[\"$\",\"h2\",null,{\"children\":\"Instructions\"}],[\"$\",\"p\",null,{\"children\":\"To unlock your reward, follow these steps\"}],[\"$\",\"ol\",null,{\"children\":[[\"$\",\"li\",null,{\"children\":\"Click each button.\"}],[\"$\",\"li\",null,{\"children\":\"View the opened page for at least 3 seconds\"}],[\"$\",\"li\",null,{\"children\":\"Return to this page and click on continue\"}],false]}]]}]]}],[\"$\",\"$L13\",null,{}]]}]\n"])</script>
'''

def test_regex(content):
    print("Testing regex on content...")
    # The regex from the module
    match = re.search(r'(?:\\"|")targeturl(?:\\"|"):(?:\\"|")(.*?)(?:\\"|")', content)
    if match:
        print(f"MATCH FOUND: {match.group(1)}")
    else:
        print("NO MATCH FOUND")

def test_live():
    url = "https://mboost.me/fdW"
    print(f"\nFetching {url}...")
    try:
        response = requests.get(url, impersonate="chrome110")
        print(f"Status Code: {response.status_code}")
        with open("mboost_dump.html", "wb") as f:
            f.write(response.content)
        print("Saved response to mboost_dump.html")
        test_regex(response.text)
    except Exception as e:
        print(f"Error fetching: {e}")

if __name__ == "__main__":
    print("--- TEST 1: User HTML ---")
    test_regex(USER_HTML)
    
    print("\n--- TEST 2: Live Fetch ---")
    test_live()
