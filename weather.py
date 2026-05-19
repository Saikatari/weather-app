import requests

# Get city name from user
city = input("enter city name: ")

# Geocoding API URL
geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

# Send request
geo_response = requests.get(geo_url)

# Convert response to Python dictionary
geo_data = geo_response.json()

# Check if city exists
if "results" in geo_data:

    # Extract coordinates
    latitude = geo_data["results"][0]["latitude"]
    longitude = geo_data["results"][0]["longitude"]

    # Weather API URL
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

    # Send weather request
    weather_response = requests.get(weather_url)

    # Convert weather response
    weather_data = weather_response.json()

    # Extract temperature
    temperature = weather_data["current"]["temperature_2m"]

    # Print output
    print("\nCity:", city)
    print("Latitude:", latitude)
    print("Longitude:", longitude)
    print("Temperature:", temperature, "°C")

else:
    print("City not found")