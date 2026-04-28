import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json
import os
from datetime import datetime

class CurrencyConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Currency Converter")
        self.root.geometry("700x500")
        self.root.resizable(False, False)

        # API configuration
        self.api_key = "YOUR_API_KEY"  # Замените на ваш ключ
        self.base_url = "https://v6.exchangerate-api.com/v6"

        # Available currencies
        self.currencies = ["USD", "EUR", "RUB", "GBP", "JPY", "CNY", "CAD", "CHF", "TRY", "INR"]

        # Load or create history file
        self.history_file = "history.json"
        self.history = self.load_history()

        # UI setup
        self.create_widgets()
        self.update_history_table()

    def create_widgets(self):
        # Frame for conversion
        frame = tk.LabelFrame(self.root, text="Конвертация валют", padx=10, pady=10)
        frame.pack(pady=10, padx=10, fill="x")

        tk.Label(frame, text="Сумма:").grid(row=0, column=0, sticky="w")
        self.amount_entry = tk.Entry(frame, width=15)
        self.amount_entry.grid(row=0, column=1, padx=5)

        tk.Label(frame, text="Из валюты:").grid(row=1, column=0, sticky="w")
        self.from_currency = ttk.Combobox(frame, values=self.currencies, width=10)
        self.from_currency.grid(row=1, column=1, padx=5)
        self.from_currency.set("USD")

        tk.Label(frame, text="В валюту:").grid(row=2, column=0, sticky="w")
        self.to_currency = ttk.Combobox(frame, values=self.currencies, width=10)
        self.to_currency.grid(row=2, column=1, padx=5)
        self.to_currency.set("EUR")

        self.convert_btn = tk.Button(frame, text="Конвертировать", command=self.convert)
        self.convert_btn.grid(row=3, column=0, columnspan=2, pady=10)

        self.result_label = tk.Label(frame, text="Результат: --", font=("Arial", 12, "bold"))
        self.result_label.grid(row=4, column=0, columnspan=2)

        # History table
        history_frame = tk.LabelFrame(self.root, text="История конвертаций", padx=10, pady=10)
        history_frame.pack(pady=10, padx=10, fill="both", expand=True)

        columns = ("Дата", "Сумма", "Из", "В", "Результат")
        self.tree = ttk.Treeview(history_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)

        scrollbar = ttk.Scrollbar(history_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        btn_frame = tk.Frame(history_frame)
        btn_frame.pack(fill="x", pady=5)
        tk.Button(btn_frame, text="Очистить историю", command=self.clear_history).pack(side="left", padx=5)

    def load_history(self):
        if os.path.exists(self.history_file):
            with open(self.history_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def save_history(self):
        with open(self.history_file, "w", encoding="utf-8") as f:
            json.dump(self.history, f, indent=4, ensure_ascii=False)

    def update_history_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for entry in self.history:
            self.tree.insert("", "end", values=(
                entry["date"], entry["amount"], entry["from_currency"],
                entry["to_currency"], entry["result"]
            ))

    def add_history_entry(self, amount, from_cur, to_cur, result):
        self.history.append({
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "amount": amount,
            "from_currency": from_cur,
            "to_currency": to_cur,
            "result": result
        })
        # Keep only last 50 records
        if len(self.history) > 50:
            self.history = self.history[-50:]
        self.save_history()
        self.update_history_table()

    def clear_history(self):
        if messagebox.askyesno("Очистка", "Удалить всю историю?"):
            self.history = []
            self.save_history()
            self.update_history_table()

    def convert(self):
        try:
            amount = float(self.amount_entry.get().replace(",", "."))
            if amount <= 0:
                messagebox.showerror("Ошибка", "Сумма должна быть положительным числом")
                return
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректное число")
            return

        from_cur = self.from_currency.get().upper()
        to_cur = self.to_currency.get().upper()

        if from_cur not in self.currencies or to_cur not in self.currencies:
            messagebox.showerror("Ошибка", "Выберите валюту из списка")
            return

        # API request
        url = f"{self.base_url}/{self.api_key}/pair/{from_cur}/{to_cur}/{amount}"
        try:
            response = requests.get(url, timeout=10)
            data = response.json()

            if data["result"] == "success":
                converted = data["conversion_result"]
                result_text = f"{amount} {from_cur} = {converted:.2f} {to_cur}"
                self.result_label.config(text=f"Результат: {result_text}")
                self.add_history_entry(amount, from_cur, to_cur, f"{converted:.2f} {to_cur}")
            else:
                messagebox.showerror("Ошибка API", "Не удалось получить курс. Проверьте API-ключ.")
        except Exception as e:
            messagebox.showerror("Ошибка соединения", f"Ошибка: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CurrencyConverter(root)
    root.mainloop()
