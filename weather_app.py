from tkinter import *
import requests
API_KEY = "ad3d31d725dab41234dd55a6a30ba930"
def get_weather():
    city = city_entry.get()
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] == 200:
            temp = data["main"]["temp"]
            weather = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]
            wind = data["wind"]["speed"]
            result_label.config(
                text=f"Temperature: {temp}°C\n"
                     f"Weather: {weather}\n"
                     f"Humidity: {humidity}%\n"
                     f"Wind Speed: {wind} m/s"
            )
        else:
            result_label.config(text="City not found")    
    except:
        result_label.config(text="Error fetching weather")        
root = Tk()
root.title("Weather Forecast App")
root.geometry("500x400")
root.config(bg="lightblue")
heading = Label(
    root,
    text="Weather Forecast App",
    font=("Arial", 20, "bold"),
    bg="lightblue"
)
heading.pack(pady=20)
city_entry = Entry(root, font=("Arial", 15), width=25)
city_entry.pack(pady=10)
search_button = Button(
    root,
    text="Get Weather",
    font=("Arial", 12, "bold"),
    bg="blue",
    fg="white",
    command=get_weather
)
search_button.pack(pady=10)
result_label = Label(
    root,
    text="",
    font=("Arial", 14),
    bg="lightblue",
    justify="left"
)
result_label.pack(pady=20)
root.mainloop()