# Warmup 1: Make Your First API Request

import requests

# API endpoint
url = "https://api.agify.io/?name=michael"

# Make the API request
response = requests.get(url)

# Print the status code
print("Status code:", response.status_code)

# Print the full JSON response
print("Response:", response.json())
