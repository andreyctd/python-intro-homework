# Warmup 3: Loop Through a JSON List

import requests
import os

# Get API key from environment variable
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    raise SystemExit

# API endpoint
url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"

# Authorization header
headers = {
    "Authorization": f"Bearer {API_KEY}"
}

# Make API request
response = requests.get(url, headers=headers)

# Check for errors
response.raise_for_status()

# Convert response to JSON
data = response.json()

# Access country list
countries = data["data"]["objects"]

# Print first 10 countries
for country in countries[:10]:
    print(country["names"]["common"])
