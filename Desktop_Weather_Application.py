import tkinter as tk
from tkinter import messagebox
import requests

# 1. Weather Data Fetch Karne Ka Function
def get_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showwarning("Warning", "Please enter a city name!")
        return
    
    # YAHA APNI API KEY AUR URL DAALEIN (Jaise aapne pehle code me likha tha)
    # Main OpenWeatherMap ka misaal de raha hoon:
    api_key = "aef3eaa3950b6749c9f91d23d0428c2b" 
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if data["cod"] == 200:
            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            desc = data["weather"][0]["description"].capitalize()
            
            # Labels ko update karna
            result_city.config(text=f"City: {city.capitalize()}")
            result_temp.config(text=f"Temperature: {temp}°C")
            result_humidity.config(text=f"Humidity: {humidity}%")
            result_weather.config(text=f"Weather: {desc}")
        else:
            messagebox.onerror("Error", "City nahi mili! Sahi naam likhein.")
            
    except Exception as e:
        messagebox.onerror("Error", "Network issue ya kuch galat hua!")

# 2. GUI Window Setup
root = tk.Tk()
root.title("Weather App")
root.geometry("400x400")
root.config(bg="#f0f4f8")  # Light gray-blue background

# Heading
title_label = tk.Label(root, text="--- WEATHER APP ---", font=("Helvetica", 16, "bold"), bg="#f0f4f8", fg="#333333")
title_label.pack(pady=15)

# Input Field
instruction_label = tk.Label(root, text="Kisi bhi city ka naam likho:", font=("Helvetica", 11), bg="#f0f4f8")
instruction_label.pack()

city_entry = tk.Entry(root, font=("Helvetica", 12), width=25, justify='center')
city_entry.pack(pady=10)

# Search Button
search_btn = tk.Button(root, text="Check Weather", font=("Helvetica", 11, "bold"), bg="#4CAF50", fg="white", width=15, command=get_weather)
search_btn.pack(pady=10)

# Separator Line
separator = tk.Frame(root, height=2, bd=1, relief="sunken", bg="#cccccc")
separator.pack(fill="x", padx=20, pady=15)

# 3. Result Display Labels
result_city = tk.Label(root, text="City: --", font=("Helvetica", 12, "bold"), bg="#f0f4f8", fg="#1a73e8")
result_city.pack(anchor="w", padx=40, pady=2)

result_temp = tk.Label(root, text="Temperature: --", font=("Helvetica", 12), bg="#f0f4f8")
result_temp.pack(anchor="w", padx=40, pady=2)

result_humidity = tk.Label(root, text="Humidity: --", font=("Helvetica", 12), bg="#f0f4f8")
result_humidity.pack(anchor="w", padx=40, pady=2)

result_weather = tk.Label(root, text="Weather: --", font=("Helvetica", 12), bg="#f0f4f8")
result_weather.pack(anchor="w", padx=40, pady=2)

# Window ko chalu rakhne ke liye
root.mainloop()
