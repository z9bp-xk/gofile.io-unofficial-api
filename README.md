# gofile.io-unofficial-api
python unofficial gofile.io api? thing
the main program is made for making direct links with download page link
## example usuage
```py
from gofile_api import *

def print_content_info(content_data, indent=0):
    prefix = "  " * indent
    print(f"{prefix}raw json: {content_data}")
    print(f"{prefix}ID: {content_data.get('id')}")
    print(f"{prefix}Name: {content_data.get('name')}")
    print(f"{prefix}Type: {content_data.get('type')}")
    print(f"{prefix}Public: {content_data.get('public')}")
    print(f"{prefix}Total Size: {content_data.get('totalSize', 0)} bytes")
    print(f"{prefix}Download Count: {content_data.get('totalDownloadCount', 0)}")
    print(f"{prefix}Create Time: {content_data.get('createTime')}")
    print(f"{prefix}Modify Time: {content_data.get('modTime')}")
    print(f"{prefix}Can Access: {content_data.get('canAccess')}")
    if 'children' in content_data:
        for child_id, child_info in content_data['children'].items():
            print(f"{prefix}  Child:")
            if child_info.get("type") == "file":
                print(f"{prefix}    ID: {child_info.get('id')}")
                print(f"{prefix}    Name: {child_info.get('name')}")
                print(f"{prefix}    Size: {child_info.get('size')} bytes")
                print(f"{prefix}    Download Count: {child_info.get('downloadCount')}")
                print(f"{prefix}    MD5: {child_info.get('md5')}")
                print(f"{prefix}    MIME Type: {child_info.get('mimetype')}")
                print(f"{prefix}    Servers: {child_info.get('servers')}")
                print(f"{prefix}    Link: {child_info.get('link')}\n")
            elif child_info.get("type") == "folder":
                print_content_info(child_info, indent + 2)
    

def main():
    input_url = input("Gofile URL: ").strip()
    content_id = extract_content_id(input_url)
    token = get_guest_token()
    content_data = get_content_json(content_id, token)
    print()
    print_content_info(content_data)
```
## example output
```
Gofile URL: https://gofile.io/d/STzdQi
extracting content id..
successfully fetched contentid: STzdQi
fetching guest token..
succesfully fetched guest account token: *******************(hidden for security reasons it will be visible when you run it)
fetching content json..
fetching website token..
successfully fetched website token: 4fd6sg89d7s6
succesfully fetched content json

raw json: {'canAccess': True, 'id': 'e97afe90-d84c-47ce-bc3c-cc8a9d51b446', 'type': 'folder', 'name': 'STzdQi', 'createTime': 1766239609, 'modTime': 1766239610, 'code': 'STzdQi', 'public': True, 'totalDownloadCount': 2, 'totalSize': 48, 'childrenCount': 2, 'children': {'7d3132db-3a98-46c4-8403-07c8e3a5d5a8': {'canAccess': True, 'id': '7d3132db-3a98-46c4-8403-07c8e3a5d5a8', 'parentFolder': 'e97afe90-d84c-47ce-bc3c-cc8a9d51b446', 'type': 'file', 'name': '새 텍스트 문서 - 복사본.txt', 'createTime': 1766239610, 'modTime': 1766239610, 'size': 24, 'downloadCount': 1, 'md5': 'b4d6624c0a081604095aa3bb4d67b08b', 'mimetype': 'text/plain; charset=utf-8', 'servers': ['cold-na-phx-1'], 'serverSelected': 'cold-na-phx-1', 'link': 'https://cold-na-phx-1.gofile.io/download/web/7d3132db-3a98-46c4-8403-07c8e3a5d5a8/%EC%83%88%20%ED%85%8D%EC%8A%A4%ED%8A%B8%20%EB%AC%B8%EC%84%9C%20-%20%EB%B3%B5%EC%82%AC%EB%B3%B8.txt'}, '129db69a-f67e-47e5-99b6-2131d7e9a9b5': {'canAccess': True, 'id': '129db69a-f67e-47e5-99b6-2131d7e9a9b5', 'parentFolder': 'e97afe90-d84c-47ce-bc3c-cc8a9d51b446', 'type': 'file', 'name': '새 텍스트 문서.txt', 'createTime': 1766239610, 'modTime': 1766239610, 'size': 24, 'downloadCount': 1, 'md5': 'b4d6624c0a081604095aa3bb4d67b08b', 'mimetype': 'text/plain; charset=utf-8', 'servers': ['cold-na-phx-1'], 'serverSelected': 'cold-na-phx-1', 'link': 'https://cold-na-phx-1.gofile.io/download/web/129db69a-f67e-47e5-99b6-2131d7e9a9b5/%EC%83%88%20%ED%85%8D%EC%8A%A4%ED%8A%B8%20%EB%AC%B8%EC%84%9C.txt'}}}
ID: e97afe90-d84c-47ce-bc3c-cc8a9d51b446
Name: STzdQi
Type: folder
Public: True
Total Size: 48 bytes
Download Count: 2
Create Time: 1766239609
Modify Time: 1766239610
Can Access: True
  Child:
    ID: 7d3132db-3a98-46c4-8403-07c8e3a5d5a8
    Name: 새 텍스트 문서 - 복사본.txt
    Size: 24 bytes
    Download Count: 1
    MD5: b4d6624c0a081604095aa3bb4d67b08b
    MIME Type: text/plain; charset=utf-8
    Servers: ['cold-na-phx-1']
    Link: https://cold-na-phx-1.gofile.io/download/web/7d3132db-3a98-46c4-8403-07c8e3a5d5a8/%EC%83%88%20%ED%85%8D%EC%8A%A4%ED%8A%B8%20%EB%AC%B8%EC%84%9C%20-%20%EB%B3%B5%EC%82%AC%EB%B3%B8.txt

  Child:
    ID: 129db69a-f67e-47e5-99b6-2131d7e9a9b5
    Name: 새 텍스트 문서.txt
    Size: 24 bytes
    Download Count: 1
    MD5: b4d6624c0a081604095aa3bb4d67b08b
    MIME Type: text/plain; charset=utf-8
    Servers: ['cold-na-phx-1']
    Link: https://cold-na-phx-1.gofile.io/download/web/129db69a-f67e-47e5-99b6-2131d7e9a9b5/%EC%83%88%20%ED%85%8D%EC%8A%A4%ED%8A%B8%20%EB%AC%B8%EC%84%9C.txt
```
as you can see, you can use the json for direct link like: https://cold-na-phx-1.gofile.io/download/web/129db69a-f6.......
it is useful because only premium api users can use direct link api(officially)
(check https://gofile.io/api)

## contacts
discord: z9bp

korean/english
