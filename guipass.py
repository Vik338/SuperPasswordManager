import tkinter as tk
from tkinter import messagebox
import random
import os

def generate_logic():
    service = entry_service.get()
    length_str = entry_length.get()

    if not service:
        messagebox.showwarning("Ошибка", "Введите название сервиса!")
        return
    if not length_str.isdigit():
        messagebox.showerror("Ошибка", "Длина должна быть числом!")
        return

    length = int(length_str)
    
    chars = "+-/*!&$#?=@<>abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    password = ""
    for i in range(length):
        password += random.choice(chars)

    entry_result.delete(0, tk.END) # Очищаем старое
    entry_result.insert(0, password) # Вставляем новое

    save_to_file(service, password)

def save_to_file(service, password):
    folder_name = "Passwords"
    if not os.path.exists(folder_name):
        os.mkdir(folder_name)
    
    file_path = os.path.join(folder_name, "my_passwords.txt")
    
    with open(file_path, "a", encoding="utf-8") as file:
        file.write("\n----------------------------------------\n")
        file.write(f"Сервис: {service}\n")
        file.write(f"Пароль: {password}\n")
        file.write("----------------------------------------\n")
    
    messagebox.showinfo("Успех", f"Пароль для {service} сохранен!")

window = tk.Tk()
window.title("Hacker Password Manager")
window.geometry("400x350") # Размер окна

label_title = tk.Label(window, text="ГЕНЕРАТОР ПАРОЛЕЙ", font=("Arial", 16, "bold"))
label_title.pack(pady=10)

tk.Label(window, text="Название сервиса:").pack()
entry_service = tk.Entry(window, width=30)
entry_service.pack(pady=5)

tk.Label(window, text="Длина пароля:").pack()
entry_length = tk.Entry(window, width=10)
entry_length.insert(0, "12") # По умолчанию ставим 12
entry_length.pack(pady=5)

btn_generate = tk.Button(window, text="СГЕНЕРИРОВАТЬ И СОХРАНИТЬ", 
                         bg="black", fg="white", # Черная кнопка, белый текст
                         command=generate_logic)
btn_generate.pack(pady=20)

tk.Label(window, text="Твой пароль:").pack()
entry_result = tk.Entry(window, width=40, font=("Consolas", 10))
entry_result.pack(pady=5)

window.mainloop()