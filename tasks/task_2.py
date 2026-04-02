from io import BytesIO
from PIL import Image, ImageTk
import random
import requests
import tkinter as tk

def get_random_pictures():
    is_cat = random.choice([True, False])
    if is_cat:
        url = "https://api.thecatapi.com/v1/images/search"
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            image_url = data[0]['url']
        except requests.exceptions.RequestException as e:
            raise Exception(f"Ошибка при запросе к Dog API: {e}")
    else:
        url = "https://dog.ceo/api/breeds/image/random"
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            image_url = data['message']
        except requests.exceptions.RequestException as e:
            raise Exception(f"Ошибка при запросе к Dog API: {e}")
    try:
        img_response = requests.get(image_url)
        img_response.raise_for_status()

        img_data = BytesIO(img_response.content)
        pil_image = Image.open(img_data)

        max_width, max_height = 800, 600
        try:
            pil_image.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
        except AttributeError:
            pil_image.thumbnail((max_width, max_height), Image.ANTIALIAS)

        tk_image = ImageTk.PhotoImage(pil_image)

        image_label.config(image=tk_image)
        image_label.image = tk_image

    except Exception as e:
        print(f"Ошибка при загрузке изображения: {e}")
        type_label.config(text=f"Ошибка загрузки: {e}")
        
def main():
    global type_label, image_label

    root = tk.Tk()
    root.title("dogORcat (tkinter)")
    root.geometry("980x720")
    root.configure(bg="white")

    button_frame = tk.Frame(root, bg="white")
    button_frame.pack(pady=10)

    tk.Button(button_frame, text="Получить картинку",
               command=get_random_pictures, bg="#3498db", fg="white", 
               font=("Arial", 10)).pack(side=tk.LEFT, padx=5)

    tk.Button(button_frame, text="Выход",
            command=root.destroy, bg="#e74c3c",
            fg="white").pack(side=tk.LEFT, padx=5)
    
    type_label = tk.Label(root, text="Нажмите кнопку, чтобы получить фото кота или собаки", bg="white", font=("Arial", 10), wraplength=900)
    type_label.pack(pady=5)
    
    image_label = tk.Label(root, bg="white", relief=tk.SUNKEN, bd=2)
    image_label.pack(pady=10, padx=10, expand=True, fill=tk.BOTH)   
    root.mainloop()

if __name__ == "__main__":
    main()