import tkinter as tk
from tkinter import messagebox, ttk
import requests
import json
import os

API_URL = "https://open.er-api.com/v6/latest/USD"
HISTORY_FILE = "history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except:
                return []
    return []

history = load_history()

def get_rates():
    try:
        response = requests.get(API_URL)
        return response.json().get("rates", {})
    except:
        return {"EUR": 0.92, "RUB": 92.0, "GBP": 0.79}

rates = get_rates()

def convert():
    global history
    try:
        amount_text = amount_entry.get()
        amount = float(amount_text)
        
        if amount <= 0:
            messagebox.showwarning("Ошибка", "Сумма должна быть больше нуля")
            return

        target = currency_var.get()
        rate = rates.get(target, 0)
        result = round(amount * rate, 2)

        result_label.config(text=f"Результат: {result} {target}")

        new_record = {"amount": amount, "currency": target, "result": result}
        history.append(new_record)
        
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=4)
        
        update_table()

    except ValueError:
        messagebox.showwarning("Ошибка", "Введите число!")

def update_table():
    for i in history_tree.get_children():
        history_tree.delete(i)
    for item in reversed(history[-10:]):
        history_tree.insert("", tk.END, values=(item["amount"], item["currency"], item["result"]))

window = tk.Tk()
window.title("Currency Converter")
window.geometry("400x500")

tk.Label(window, text="Сумма в USD:").pack(pady=5)
amount_entry = tk.Entry(window)
amount_entry.pack(pady=5)

tk.Label(window, text="Выберите валюту:").pack(pady=5)
currency_var = tk.StringVar(value="RUB")
currency_menu = ttk.Combobox(window, textvariable=currency_var)
currency_menu['values'] = list(rates.keys())
currency_menu.pack(pady=5)

tk.Button(window, text="Конвертировать", command=convert).pack(pady=15)

result_label = tk.Label(window, text="Результат: ", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

history_tree = ttk.Treeview(window, columns=("USD", "Valuta", "Total"), show='headings', height=8)
history_tree.heading("USD", text="USD")
history_tree.heading("Valuta", text="Валюта")
history_tree.heading("Total", text="Итог")
history_tree.column("USD", width=80)
history_tree.column("Valuta", width=80)
history_tree.column("Total", width=100)
history_tree.pack(pady=10)

update_table()

window.mainloop()