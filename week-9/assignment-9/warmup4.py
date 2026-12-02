# Warmup 4: Handle Request Errors

import requests

url = "https://thisurldoesnotexist.example.com"

try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        print("Request successful!")
        print(response.json())
    else:
        print(f"Error: Server returned status code {response.status_code}")

except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.")
    