# Warmup 2: Access Specific JSON Fields

import requests

# API endpoint
url = "https://api.agify.io/?name=michael"

# Make the API request
response = requests.get(url)

# Convert JSON response into a Python dictionary
data = response.json()

# Access specific fields
print("Name:", data.get("name"))
print("Predicted age:", data.get("age"))

# Try accessing a key that doesn't exist
birthday = data.get("birthday", "Not available")
print("Birthday:", birthday)
