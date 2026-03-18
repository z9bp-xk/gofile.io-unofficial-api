import requests
import re
from urllib.parse import urlparse

def get_website_token():
    print('fetching website token..')
    url = "https://gofile.io/dist/js/config.js"
    response = requests.get(url)
    response.raise_for_status()
    js_content = response.text

    match = re.search(r'appdata\.wt\s*=\s*"(.+?)"', js_content)
    if not match:
        raise Exception("failed to extract X-Website-Token")
    websitetoken = match.group(1)
    print(f'successfully fetched website token: {websitetoken}')
    return websitetoken

def get_guest_token(api_server="api"):
    print('fetching guest token..')
    url = f"https://{api_server}.gofile.io/accounts"
    response = requests.post(url)
    response.raise_for_status()
    data = response.json()
    if data['status'] != "ok":
        raise Exception(f"Failed to create guest account: {data['status']}")
    token = data['data']['token']
    print(f'succesfully fetched guest account token: {token}')
    return token

def extract_content_id(input_url):
    print('extracting content id..')
    parsed = urlparse(input_url)
    path_parts = parsed.path.strip("/").split("/")
    if len(path_parts) < 2:
        raise Exception("Invalid Gofile URL")
    contentid = path_parts[1]
    print(f'successfully fetched contentid: {contentid}')
    return contentid

def get_content_json(content_id, token, api_server="api"):
    print('fetching content json..')
    website_token = get_website_token()
    url = f"https://{api_server}.gofile.io/contents/{content_id}"
    headers = {
        "Authorization": f"Bearer {token}",
        "X-Website-Token": website_token
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    data = response.json()
    if data['status'] != "ok":
        raise Exception(f"Failed to fetch content: {data['status']}")
    print('succesfully fetched content json')
    return data['data']
