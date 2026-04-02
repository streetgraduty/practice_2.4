from datetime import datetime
import requests
import tkinter as tk
from tkinter import scrolledtext, Entry, messagebox

geo_url = "https://geocoding-api.open-meteo.com/v1/search"

def get_weather():
    city = city_entry.get().strip() 
    
    if not city:
        messagebox.showwarning("Предупреждение", "Введите название города")
        return
    
    params = {
        "name": city,
        "count": 1,
        "language": "ru",
        "format": "json"
    }
    
    try:
        answer_geo = requests.get(geo_url, params=params)
        data_geo = answer_geo.json()
        
        if not data_geo.get('results'):
            messagebox.showerror("Ошибка", f"Город '{city}' не найден")
            return

        latitude = data_geo['results'][0]['latitude']
        the_length = data_geo['results'][0]['longitude']
        name = data_geo['results'][0]['name']
        
        adres_weather = "https://api.open-meteo.com/v1/forecast"
        params_weather = {
            "latitude": latitude,
            "longitude": the_length,
            "current_weather": True
        }
        
        answer_weather = requests.get(adres_weather, params=params_weather)
        data_weather = answer_weather.json()
        
        temperature = data_weather['current_weather']['temperature']
        wind = data_weather['current_weather']['windspeed']
        time_forecast = data_weather['current_weather']['time']
        po_chelsiya = data_weather['current_weather_units']['temperature']
        speed = data_weather['current_weather_units']['windspeed']
        current_time = datetime.now()
        
        output_text = f"""
{'='*50}
Погода в городе: {name}
{'='*50}
Текущее время: {current_time.strftime('%Y-%m-%d %H:%M:%S')}
Время прогноза: {time_forecast}
Температура: {temperature} {po_chelsiya}
Ветер: {wind} {speed}
{'='*50}
        """

        output.delete("1.0", tk.END)
        output.insert(tk.END, output_text)
        
    except requests.RequestException as e:
        messagebox.showerror("Ошибка сети", f"Не удалось получить данные: {e}")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Произошла ошибка: {e}")

def main():
    global city_entry, output
    
    root = tk.Tk()
    root.title("weatherAPI (Tkinter)")
    root.geometry("720x620")
    root.configure(bg="white")

    input_frame = tk.Frame(root, bg="white")
    input_frame.pack(pady=10)
    
    tk.Label(input_frame, text="Введите город:", bg="white", font=("Arial", 12)).pack(side=tk.LEFT, padx=(15,5))
    city_entry = Entry(input_frame, width=30, font=("Arial", 12))
    city_entry.pack(side=tk.LEFT, padx=5)
    
    button_frame = tk.Frame(root, bg="white")
    button_frame.pack(pady=10)
    
    tk.Button(button_frame, text="Получить погоду", command=get_weather, 
              bg="#3498db", fg="white", font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Очистить", command=lambda:
              output.delete("1.0", tk.END), bg="#95a5a6", fg="white").pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Выход", width=12, 
              command=root.destroy, bg="#e74c3c", fg="white").pack(side=tk.LEFT, padx=5)
    
    output = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Consolas", 10))
    output.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
    
    root.mainloop()

if __name__ == "__main__":
    main()