import requests
from bs4 import BeautifulSoup as soup
import re, json

def extract_values(obj, target_key):
    if type(obj) == dict:
        if target_key in obj:
            yield obj.get(target_key)
        for value in obj.values():
            yield from extract_values(value, target_key)
    elif type(obj) == list:
        for item in obj:
            yield from extract_values(item, target_key)
    else:
        pass

def get_playlist_data(url: str) -> dict:
    try:
        response = requests.get(url, timeout=10)
        complete_text = response.text
        
        pattern = "var ytInitialData =(.*?);"
        match = re.search(pattern, complete_text)
        playlist_data = json.loads(match.group(1))
    except requests.exceptions.RequestException as e:
        print(f"ERROR: Failed to fetch playlist data - {e}")
        return {}
    except AttributeError as e:
        print("Failed to parse json attributes", e)
        return {}
    except json.JSONDecodeError as e:
        print("Bad JSoN error", e)
        return {}

    return playlist_data