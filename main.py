import requests
import json

class WeatherAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5/"

    def get_weather(self, city):
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }
        response = requests.get(self.base_url + "weather", params=params)
        return response.json()

    def get_forecast(self, city):
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }
        response = requests.get(self.base_url + "forecast", params=params)
        return response.json()

    def get_weather_by_id(self, city_id):
        params = {
            "id": city_id,
            "appid": self.api_key,
            "units": "metric"
        }
        response = requests.get(self.base_url + "weather", params=params)
        return response.json()

    def get_forecast_by_id(self, city_id):
        params = {
            "id": city_id,
            "appid": self.api_key,
            "units": "metric"
        }
        response = requests.get(self.base_url + "forecast", params=params)
        return response.json()

class WeatherData:
    def __init__(self, data):
        self.data = data

    def get_temperature(self):
        return self.data["main"]["temp"]

    def get_humidity(self):
        return self.data["main"]["humidity"]

    def get_weather_description(self):
        return self.data["weather"][0]["description"]

    def get_city(self):
        return self.data["name"]

def main():
    api_key = "YOUR_API_KEY"
    weather_api = WeatherAPI(api_key)
    city = "Tashkent"
    weather_data = weather_api.get_weather(city)
    weather = WeatherData(weather_data)
    print("Shahar: ", weather.get_city())
    print("Harorat: ", weather.get_temperature())
    print("Namlik: ", weather.get_humidity())
    print("Ob-havo: ", weather.get_weather_description())
    forecast = weather_api.get_forecast(city)
    for data in forecast["list"]:
        print("Sanasi: ", data["dt_txt"])
        print("Harorat: ", data["main"]["temp"])
        print("Namlik: ", data["main"]["humidity"])
        print("Ob-havo: ", data["weather"][0]["description"])
        print()

if __name__ == "__main__":
    main()