# Part 2: Mini-Project — Country Explorer CLI

import requests
import os
import sys


# Get API key from environment variable
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("Error: RESTCOUNTRIES_API_KEY is not set.")
    sys.exit()


# Fetch countries from the API
url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

try:
    response = requests.get(url, headers=headers, timeout=10)

    if response.status_code != 200:
        print(f"Error: Server returned status code {response.status_code}")
        sys.exit()

    data = response.json()

except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.")
    sys.exit()

except ValueError:
    print("Error: Could not read the server response.")
    sys.exit()


# Parse JSON into a list of country dictionaries
countries = []

for item in data["data"]["objects"]:

    name_data = item.get("names", {})
    name = name_data.get("common") or name_data.get("official", "Unknown")

    capitals = item.get("capitals", [])
    if capitals:
        capital = capitals[0].get("name", "N/A")
    else:
        capital = "N/A"

    country = {
        "name": name,
        "capital": capital,
        "region": item.get("region", "N/A"),
        "population": item.get("population", 0)
    }

    countries.append(country)


print(f"Successfully loaded {len(countries)} countries.")


# Display country information
def display_country(country):
    print(
        f"{country['name']} — "
        f"Capital: {country['capital']} | "
        f"Region: {country['region']} | "
        f"Population: {country['population']:,}"
    )


# Main menu
while True:
    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")

    choice = input("Choose an option (1-3): ").strip()

    # Option 1: Search by country name
    if choice == "1":
        search_term = input("Search: ").strip().lower()

        matches = [
            country for country in countries
            if search_term in country["name"].lower()
        ]

        if matches:
            for country in matches:
                display_country(country)
        else:
            print("No countries found.")

    # Option 2: Filter by region
    elif choice == "2":
        region_name = input("Enter region: ").strip().lower()

        matches = [
            country for country in countries
            if country["region"].lower() == region_name
        ]

        matches.sort(
            key=lambda country: country["population"],
            reverse=True
        )

        if matches:
            for country in matches:
                display_country(country)
        else:
            print("No countries found in that region.")

    # Option 3: Quit
    elif choice == "3":
        print("Thank you for using Country Explorer!")
        break

    else:
        print("Invalid option. Please choose 1, 2, or 3.")
        