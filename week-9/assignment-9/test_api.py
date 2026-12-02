# Test API key with Python

import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    raise SystemExit

url = "https://restcountries.com/v3.1/all"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    countries = response.json()
    print(f"Success! Retrieved {len(countries)} countries.")
else:
    print(f"Error: HTTP {response.status_code}")
