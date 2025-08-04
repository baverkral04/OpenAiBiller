import json
import requests

def get_org_usage(api_key: str, start_time: int, limit: int):
    url = "https://api.openai.com/v1/organization/usage/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    params = {
        "start_time": start_time,
        "limit": limit
    }
    resp = requests.get(url, headers=headers, params=params)
    resp.raise_for_status()
    return resp.json()

if __name__ == "__main__":
    # Replace with your actual key, or load from an environment variable:
    api_key = ""
    data = get_org_usage(api_key, 1730419200, 1)
    print(json.dumps(data, indent=2))