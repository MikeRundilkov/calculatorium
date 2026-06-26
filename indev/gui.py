import tkinter as tk
from tkinter import ttk, messagebox

from calculator import EngineeringCalculator


class CalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Инженерный калькулятор")
        self.root.geometry("600x450")
        self.root.resizable(False, False)

        self.calculator = EngineeringCalculator()

        self.create_widgets()

    def create_widgets(self):
        self.tabs = ttk.Notebook(self.root)

        self.arithmetic_tab = ttk.Frame(self.tabs)
        self.trigonometry_tab = ttk.Frame(self.tabs)
        self.history_tab = ttk.Frame(self.tabs)

        self.tabs.add(self.arithmetic_tab, text="Базовая математика")
        self.tabs.add(self.trigonometry_tab, text="Тригонометрия")
        self.tabs.add(self.history_tab, text="История")

        self.tabs.pack(expand=True, fill="both", padx=10, pady=10)

        self.create_arithmetic_tab()
        self.create_trigonometry_tab()
        self.create_history_tab()

    # ---------- БАЗОВАЯ МАТЕМАТИКА ----------

    def create_arithmetic_tab(self):
        title = ttk.Label(
            self.arithmetic_tab,
            text="Базовая математика",
            font=("Arial", 16)
        )
        title.pack(pady=10)

        input_frame = ttk.Frame(self.arithmetic_tab)
        input_frame.pack(pady=10)

        ttk.Label(input_frame, text="Первое число:").grid(row=0, column=0, padx=5, pady=5)
        self.first_number_entry = ttk.Entry(input_frame, width=20)
        self.first_number_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(input_frame, text="Второе число:").grid(row=1, column=0, padx=5, pady=5)
        self.second_number_entry = ttk.Entry(input_frame, width=20)
        self.second_number_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(input_frame, text="Операция:").grid(row=2, column=0, padx=5, pady=5)

        self.arithmetic_operation = ttk.Combobox(
            input_frame,
            values=[
                "Сложение (+)",
                "Вычитание (-)",
                "Умножение (*)",
                "Деление (/)"
            ],
            state="readonly",
            width=17
        )
        self.arithmetic_operation.grid(row=2, column=1, padx=5, pady=5)
        self.arithmetic_operation.current(0)

        calculate_button = ttk.Button(
            self.arithmetic_tab,
            text="Вычислить",
            command=self.calculate_arithmetic
        )
        calculate_button.pack(pady=10)

        self.arithmetic_result_label = ttk.Label(
            self.arithmetic_tab,
            text="Результат: ",
            font=("Arial", 13)
        )
        self.arithmetic_result_label.pack(pady=10)

    def calculate_arithmetic(self):
        try:
            a = self.get_float_from_entry(self.first_number_entry, "первое число")
            b = self.get_float_from_entry(self.second_number_entry, "второе число")

            operation = self.arithmetic_operation.get()

            if operation == "Сложение (+)":
                result = self.calculator.arithmetic.add(a, b)
            elif operation == "Вычитание (-)":
                result = self.calculator.arithmetic.subtract(a, b)
            elif operation == "Умножение (*)":
                result = self.calculator.arithmetic.multiply(a, b)
            elif operation == "Деление (/)":
                result = self.calculator.arithmetic.divide(a, b)
            else:
                raise ValueError("Неизвестная операция")

            self.arithmetic_result_label.config(text=f"Результат: {result}")
            self.update_history()

        except Exception as error:
            messagebox.showerror("Ошибка", str(error))

    # ---------- ТРИГОНОМЕТРИЯ ----------

    def create_trigonometry_tab(self):
        title = ttk.Label(
            self.trigonometry_tab,
            text="Тригонометрия",
            font=("Arial", 16)
        )
        title.pack(pady=10)

        input_frame = ttk.Frame(self.trigonometry_tab)
        input_frame.pack(pady=10)

        ttk.Label(input_frame, text="Угол:").grid(row=0, column=0, padx=5, pady=5)
        self.angle_entry = ttk.Entry(input_frame, width=20)
        self.angle_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(input_frame, text="Режим угла:").grid(row=1, column=0, padx=5, pady=5)

        self.angle_mode = ttk.Combobox(
            input_frame,
            values=["degrees", "radians"],
            state="readonly",
            width=17
        )
        self.angle_mode.grid(row=1, column=1, padx=5, pady=5)
        self.angle_mode.current(0)

        ttk.Label(input_frame, text="Функция:").grid(row=2, column=0, padx=5, pady=5)

        self.trigonometry_operation = ttk.Combobox(
            input_frame,
            values=[
                "sin",
                "cos",
                "tan"
            ],
            state="readonly",
            width=17
        )
        self.trigonometry_operation.grid(row=2, column=1, padx=5, pady=5)
        self.trigonometry_operation.current(0)

        calculate_button = ttk.Button(
            self.trigonometry_tab,
            text="Вычислить",
            command=self.calculate_trigonometry
        )
        calculate_button.pack(pady=10)

        self.trigonometry_result_label = ttk.Label(
            self.trigonometry_tab,
            text="Результат: ",
            font=("Arial", 13)
        )
        self.trigonometry_result_label.pack(pady=10)

    def calculate_trigonometry(self):
        try:
            angle = self.get_float_from_entry(self.angle_entry, "угол")
            operation = self.trigonometry_operation.get()

            self.calculator.trigonometry.angle_mode = self.angle_mode.get()

            if operation == "sin":
                result = self.calculator.trigonometry.sin(angle)
            elif operation == "cos":
                result = self.calculator.trigonometry.cos(angle)
            elif operation == "tan":
                result = self.calculator.trigonometry.tan(angle)
            else:
                raise ValueError("Неизвестная тригонометрическая функция")

            self.trigonometry_result_label.config(text=f"Результат: {result}")
            self.update_history()

        except Exception as error:
            messagebox.showerror("Ошибка", str(error))

    # ---------- ИСТОРИЯ ----------

    def create_history_tab(self):
        title = ttk.Label(
            self.history_tab,
            text="История вычислений",
            font=("Arial", 16)
        )
        title.pack(pady=10)

        self.history_text = tk.Text(
            self.history_tab,
            width=65,
            height=15,
            state="disabled"
        )
        self.history_text.pack(pady=10)

        button_frame = ttk.Frame(self.history_tab)
        button_frame.pack(pady=5)

        update_button = ttk.Button(
            button_frame,
            text="Обновить",
            command=self.update_history
        )
        update_button.grid(row=0, column=0, padx=5)

        clear_button = ttk.Button(
            button_frame,
            text="Очистить историю",
            command=self.clear_history
        )
        clear_button.grid(row=0, column=1, padx=5)

    def update_history(self):
        self.history_text.config(state="normal")
        self.history_text.delete("1.0", tk.END)

        records = self.calculator.get_history()

        if not records:
            self.history_text.insert(tk.END, "История пока пустая.")
        else:
            for index, record in enumerate(records, start=1):
                line = (
                    f"{index}. [{record['category']}] "
                    f"{record['expression']} = {record['result']}\n"
                )
                self.history_text.insert(tk.END, line)

        self.history_text.config(state="disabled")

    def clear_history(self):
        self.calculator.clear_history()
        self.update_history()
        messagebox.showinfo("История", "История очищена.")

    # ---------- ВСПОМОГАТЕЛЬНЫЕ МЕТОДЫ ----------

    def get_float_from_entry(self, entry, field_name):
        value = entry.get().strip().replace(",", ".")

        if value == "":
            raise ValueError(f"Поле '{field_name}' не должно быть пустым")

        try:
            return float(value)
        except ValueError:
            raise ValueError(f"В поле '{field_name}' должно быть число")


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorGUI(root)
    root.mainloop()