import requests

def get_weather(city):
    # Free API key from OpenWeatherMap
    api_key = "your_api_key_here" 
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    
    # Complete URL with city and metric units
    url = f"{base_url}q={city}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if data["cod"] == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            print(f"Weather in {city}: {temp}°C, {desc.capitalize()}")
        else:
            print("City not found. Please check the name.")
            
    except Exception as e:
        print("Error connecting to the weather service.")

# Main Program
user_city = input("Enter city name: ")
get_weather(user_city)
