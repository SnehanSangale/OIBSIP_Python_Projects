import requests


# ------------------ GET COORDINATES FROM CITY ------------------
def get_coordinates(city):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        if "results" in data:
            latitude = data["results"][0]["latitude"]
            longitude = data["results"][0]["longitude"]
            return latitude, longitude
        else:
            return None
    else:
        return None


# ------------------ GET WEATHER DATA ------------------
def get_weather(lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        return None


# ------------------ WEATHER ADVICE FEATURE (Unique Add-On) ------------------
def weather_advice(temp):
    if temp < 10:
        return "It's quite cold. Wear warm clothes."
    elif 10 <= temp < 25:
        return "Weather is pleasant. Enjoy your day!"
    else:
        return "It's hot outside. Stay hydrated."


# ------------------ UNIT CONVERSION ------------------
def convert_temperature(temp, unit):
    if unit.lower() == "f":
        return (temp * 9/5) + 32
    return temp


# ------------------ MAIN PROGRAM ------------------
def main():
    print("\n------ BASIC WEATHER APP ------")

    city = input("Enter city name: ")

    coordinates = get_coordinates(city)

    if not coordinates:
        print("City not found. Please try again.")
        return

    lat, lon = coordinates
    weather_data = get_weather(lat, lon)

    if not weather_data:
        print("Unable to fetch weather data.")
        return

    current = weather_data["current_weather"]
    temperature = current["temperature"]
    windspeed = current["windspeed"]

    unit_choice = input("Choose temperature unit (C/F): ")

    final_temp = convert_temperature(temperature, unit_choice)

    unit_symbol = "°F" if unit_choice.lower() == "f" else "°C"

    print("\n------ CURRENT WEATHER ------")
    print(f"City: {city}")
    print(f"Temperature: {round(final_temp, 2)} {unit_symbol}")
    print(f"Wind Speed: {windspeed} km/h")

    print("Advice:", weather_advice(temperature))


# ------------------ RUN PROGRAM ------------------
main()
