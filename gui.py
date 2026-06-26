import math
import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np

from calculator import EngineeringCalculator


class CalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Инженерный калькулятор")
        self.root.geometry("750x650")
        self.root.resizable(False, False)

        self.calculator = EngineeringCalculator()

        self.create_widgets()

    def create_widgets(self):
        self.tabs = ttk.Notebook(self.root)

        self.arithmetic_tab = ttk.Frame(self.tabs)
        self.trigonometry_tab = ttk.Frame(self.tabs)
        self.matrix_tab = ttk.Frame(self.tabs)
        self.graph_tab = ttk.Frame(self.tabs)
        self.integration_tab = ttk.Frame(self.tabs)
        self.history_tab = ttk.Frame(self.tabs)
        self.custom_tab = ttk.Frame(self.tabs)

        self.tabs.add(self.arithmetic_tab, text="Базовая математика")
        self.tabs.add(self.trigonometry_tab, text="Тригонометрия")
        self.tabs.add(self.matrix_tab, text="Матрицы")
        self.tabs.add(self.graph_tab, text="Графики")
        self.tabs.add(self.integration_tab, text="Интегрирование")
        self.tabs.add(self.history_tab, text="История")
        self.tabs.add(self.custom_tab, text="Пользовательская")

        self.tabs.pack(expand=True, fill="both", padx=10, pady=10)

        self.create_arithmetic_tab()
        self.create_trigonometry_tab()
        self.create_matrix_tab()
        self.create_graph_tab()
        self.create_integration_tab()
        self.create_history_tab()
        self.create_custom_tab()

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
                "tan",
                "cot",
                "asin",
                "acos",
                "atan",
                "acot"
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
            elif operation == "cot":
                result = 1/self.calculator.trigonometry.tan(angle)
            elif operation == "atan":
                result = self.calculator.trigonometry.atan(angle)
            elif operation == "atan":
                result = math.pi/2 - self.calculator.trigonometry.atan(angle)
            elif operation == "acos":
                result = self.calculator.trigonometry.acos(angle)
            elif operation == "asin":
                result = self.calculator.trigonometry.asin(angle)
            else:
                raise ValueError("Неизвестная тригонометрическая функция")

            self.trigonometry_result_label.config(text=f"Результат: {result}")
            self.update_history()

        except Exception as error:
            messagebox.showerror("Ошибка", str(error))

    # ---------- МАТРИЦЫ  ----------

    def create_matrix_tab(self):
        title = ttk.Label(
            self.matrix_tab,
            text="Операции с матрицами",
            font=("Arial", 16)
        )
        title.pack(pady=5)

        # Создаём контейнер для матриц
        matrices_container = ttk.Frame(self.matrix_tab)
        matrices_container.pack(pady=5, fill="both", expand=True)

        # ---- МАТРИЦА A ----
        left_frame = ttk.LabelFrame(matrices_container, text="Матрица A")
        left_frame.pack(side="left", padx=5, fill="both", expand=True)

        # Размеры матрицы A
        size_a_frame = ttk.Frame(left_frame)
        size_a_frame.pack(pady=5)

        ttk.Label(size_a_frame, text="Строки:").pack(side="left", padx=2)
        self.matrix_a_rows = ttk.Spinbox(size_a_frame, from_=1, to=10, width=5)
        self.matrix_a_rows.pack(side="left", padx=2)
        self.matrix_a_rows.set(2)

        ttk.Label(size_a_frame, text="Столбцы:").pack(side="left", padx=2)
        self.matrix_a_cols = ttk.Spinbox(size_a_frame, from_=1, to=10, width=5)
        self.matrix_a_cols.pack(side="left", padx=2)
        self.matrix_a_cols.set(2)

        update_a_btn = ttk.Button(size_a_frame, text="Обновить A",
                                  command=lambda: self.update_single_matrix('A'))
        update_a_btn.pack(side="left", padx=5)

        # Контейнер для ячеек матрицы A
        self.matrix_a_frame = ttk.Frame(left_frame)
        self.matrix_a_frame.pack(pady=5)

        # ---- МАТРИЦА B ----
        right_frame = ttk.LabelFrame(matrices_container, text="Матрица B")
        right_frame.pack(side="right", padx=5, fill="both", expand=True)

        # Размеры матрицы B
        size_b_frame = ttk.Frame(right_frame)
        size_b_frame.pack(pady=5)

        ttk.Label(size_b_frame, text="Строки:").pack(side="left", padx=2)
        self.matrix_b_rows = ttk.Spinbox(size_b_frame, from_=1, to=10, width=5)
        self.matrix_b_rows.pack(side="left", padx=2)
        self.matrix_b_rows.set(2)

        ttk.Label(size_b_frame, text="Столбцы:").pack(side="left", padx=2)
        self.matrix_b_cols = ttk.Spinbox(size_b_frame, from_=1, to=10, width=5)
        self.matrix_b_cols.pack(side="left", padx=2)
        self.matrix_b_cols.set(2)

        update_b_btn = ttk.Button(size_b_frame, text="Обновить B",
                                  command=lambda: self.update_single_matrix('B'))
        update_b_btn.pack(side="left", padx=5)

        # Контейнер для ячеек матрицы B
        self.matrix_b_frame = ttk.Frame(right_frame)
        self.matrix_b_frame.pack(pady=5)

        # Списки для хранения виджетов
        self.matrix_a_entries = []
        self.matrix_b_entries = []

        # Изначальное создание матриц
        self.update_single_matrix('A')
        self.update_single_matrix('B')

        # ---- ОПЕРАЦИИ ----
        op_frame = ttk.LabelFrame(self.matrix_tab, text="Операции")
        op_frame.pack(pady=5, padx=10, fill="x")

        # Выбор операции
        op_select_frame = ttk.Frame(op_frame)
        op_select_frame.pack(pady=5)

        ttk.Label(op_select_frame, text="Операция:").pack(side="left", padx=5)

        self.matrix_operation = ttk.Combobox(
            op_select_frame,
            values=[
                "Сложение (A + B)",
                "Вычитание (A - B)",
                "Умножение (A * B)",
                "Деление на скаляр (A / n)"
            ],
            state="readonly",
            width=25
        )
        self.matrix_operation.pack(side="left", padx=5)
        self.matrix_operation.current(0)

        # Поле для скаляра
        scalar_frame = ttk.Frame(op_frame)
        scalar_frame.pack(pady=5)

        ttk.Label(scalar_frame, text="Скаляр (для деления):").pack(side="left", padx=5)
        self.scalar_entry = ttk.Entry(scalar_frame, width=15)
        self.scalar_entry.pack(side="left", padx=5)
        self.scalar_entry.insert(0, "2")

        # Кнопка вычисления
        calc_btn = ttk.Button(self.matrix_tab, text="Вычислить", command=self.calculate_matrix)
        calc_btn.pack(pady=5)

        # ---- РЕЗУЛЬТАТ ----
        result_frame = ttk.LabelFrame(self.matrix_tab, text="Результат")
        result_frame.pack(pady=5, padx=10, fill="x")

        self.matrix_result_text = tk.Text(result_frame, height=6, width=70, state="disabled")
        self.matrix_result_text.pack(pady=5, padx=5)

        # Кнопка очистки результата
        clear_result_btn = ttk.Button(result_frame, text="Очистить результат",
                                      command=self.clear_matrix_result)
        clear_result_btn.pack(pady=2)

    def update_single_matrix(self, matrix_name):
        """Обновляет конкретную матрицу"""
        if matrix_name == 'A':
            frame = self.matrix_a_frame
            rows = int(self.matrix_a_rows.get())
            cols = int(self.matrix_a_cols.get())
            entries_list = self.matrix_a_entries
        else:  # matrix_name == 'B'
            frame = self.matrix_b_frame
            rows = int(self.matrix_b_rows.get())
            cols = int(self.matrix_b_cols.get())
            entries_list = self.matrix_b_entries

        # Очищаем старые виджеты
        for widget in frame.winfo_children():
            widget.destroy()

        # Очищаем список
        entries_list.clear()

        # Создаём новые виджеты
        for i in range(rows):
            row_entries = []
            for j in range(cols):
                entry = ttk.Entry(frame, width=8)
                entry.grid(row=i, column=j, padx=2, pady=2)
                entry.insert(0, "")
                row_entries.append(entry)
            entries_list.append(row_entries)

    def get_matrix_from_entries(self, entries):
        """Извлекает матрицу из виджетов Entry"""
        matrix = []
        for row in entries:
            matrix_row = []
            for entry in row:
                try:
                    value = float(entry.get().strip())
                    matrix_row.append(value)
                except ValueError:
                    raise ValueError("Матрица содержит некорректные значения")
            matrix.append(matrix_row)
        return matrix

    def clear_matrix_result(self):
        """Очищает поле результата"""
        self.matrix_result_text.config(state="normal")
        self.matrix_result_text.delete("1.0", tk.END)
        self.matrix_result_text.config(state="disabled")

    def calculate_matrix(self):
        try:
            A = self.get_matrix_from_entries(self.matrix_a_entries)
            B = self.get_matrix_from_entries(self.matrix_b_entries)

            operation = self.matrix_operation.get()

            # Проверка совместимости для некоторых операций
            if operation in ["Сложение (A + B)", "Вычитание (A - B)"]:
                if len(A) != len(B) or len(A[0]) != len(B[0]):
                    raise ValueError("Для сложения/вычитания матрицы должны быть одинакового размера!")

            if operation == "Умножение (A * B)":
                if len(A[0]) != len(B):
                    raise ValueError(f"Для умножения число столбцов A ({len(A[0])}) должно равняться числу строк B ({len(B)})!")

            # Выполняем операцию
            if operation == "Сложение (A + B)":
                result = self.calculator.matrix.MatrixAdd(A, B)
            elif operation == "Вычитание (A - B)":
                result = self.calculator.matrix.MatrixMinus(A, B)
            elif operation == "Умножение (A * B)":
                result = self.calculator.matrix.MatrixUmn(A, B)
            elif operation == "Деление на скаляр (A / n)":
                scalar = self.get_float_from_entry(self.scalar_entry, "скаляр")
                result = self.calculator.matrix.MatrixDel(A, scalar)
            else:
                raise ValueError("Неизвестная операция")

            # Отображаем результат
            self.matrix_result_text.config(state="normal")
            self.matrix_result_text.delete("1.0", tk.END)

            if isinstance(result, str):
                self.matrix_result_text.insert(tk.END, result)
            else:
                # Форматируем вывод матрицы
                for row in result:
                    # Форматируем числа для красивого вывода
                    formatted_row = [f"{x:.6g}" if isinstance(x, float) else str(x) for x in row]
                    self.matrix_result_text.insert(tk.END, "[" + " ".join(formatted_row) + "]\n")

            self.matrix_result_text.config(state="disabled")
            self.update_history()

        except Exception as error:
            messagebox.showerror("Ошибка", str(error))

    # ---------- ГРАФИКИ ----------

    def create_graph_tab(self):
        title = ttk.Label(
            self.graph_tab,
            text="Построение графиков",
            font=("Arial", 16)
        )
        title.pack(pady=10)

        info_label = ttk.Label(
            self.graph_tab,
            text="Введите математическое выражение (используйте x как переменную)",
            font=("Arial", 10)
        )
        info_label.pack(pady=5)

        examples_label = ttk.Label(
            self.graph_tab,
            text="Примеры: x**2, sin(x), cos(x), sqrt(x), x**3 + 2*x - 1",
            font=("Arial", 9),
            foreground="gray"
        )
        examples_label.pack(pady=5)

        input_frame = ttk.Frame(self.graph_tab)
        input_frame.pack(pady=10)

        ttk.Label(input_frame, text="Формула:").pack(side="left", padx=5)

        self.graph_expression = ttk.Entry(input_frame, width=40)
        self.graph_expression.pack(side="left", padx=5)
        self.graph_expression.insert(0, "x**2")

        # Границы графика
        range_frame = ttk.Frame(self.graph_tab)
        range_frame.pack(pady=5)

        ttk.Label(range_frame, text="X min:").pack(side="left", padx=5)
        self.x_min_entry = ttk.Entry(range_frame, width=10)
        self.x_min_entry.pack(side="left", padx=5)
        self.x_min_entry.insert(0, "-10")

        ttk.Label(range_frame, text="X max:").pack(side="left", padx=5)
        self.x_max_entry = ttk.Entry(range_frame, width=10)
        self.x_max_entry.pack(side="left", padx=5)
        self.x_max_entry.insert(0, "10")

        plot_btn = ttk.Button(
            self.graph_tab,
            text="Построить график",
            command=self.plot_graph
        )
        plot_btn.pack(pady=10)

        # Информация о результате (для истории)
        self.graph_result_label = ttk.Label(
            self.graph_tab,
            text="График построен",
            font=("Arial", 10),
            foreground="green"
        )
        self.graph_result_label.pack(pady=5)

    def plot_graph(self):
        try:
            expression = self.graph_expression.get().strip()
            if not expression:
                raise ValueError("Введите выражение")

            x_min = self.get_float_from_entry(self.x_min_entry, "X min")
            x_max = self.get_float_from_entry(self.x_max_entry, "X max")

            if x_min >= x_max:
                raise ValueError("X min должен быть меньше X max")

            # Сохраняем в историю
            self.calculator._history.add_records(
                category="График",
                operation=f"График: y = {expression}",
                result=f"x ∈ [{x_min}, {x_max}]"
            )

            # Строим график
            self.calculator.graphic.plot_expression(expression, x_min, x_max)

            self.graph_result_label.config(text=f"График y = {expression} построен")
            self.update_history()

        except Exception as error:
            messagebox.showerror("Ошибка", str(error))

    # ---------- ИНТЕГРИРОВАНИЕ ----------

    def create_integration_tab(self):
        title = ttk.Label(
            self.integration_tab,
            text="Численное интегрирование",
            font=("Arial", 16)
        )
        title.pack(pady=5)

        # Список доступных функций
        self.functions = {
            "x² + 3x": self.calculator.integration.func1,
            "x² + 3x + 1": self.calculator.integration.func2,
            "x³ - 2x + 5": self.calculator.integration.func3,
            "sin(x) + cos(x)": self.calculator.integration.func4,
            "2x² - 4x + 1": self.calculator.integration.func5,
            "x²": self.calculator.integration.square,
            "sin(x)": self.calculator.integration.sine,
            "e^x + x": self.calculator.integration.exp_plus_x,
            "3x + 1": self.calculator.integration.linear,
            "x⁴ - 2x³ + 3x² - 4x + 5": self.calculator.integration.polynomial
        }

        # Выбор функции
        func_frame = ttk.LabelFrame(self.integration_tab, text="Выберите функцию")
        func_frame.pack(pady=5, padx=10, fill="x")

        self.selected_function = tk.StringVar()
        function_list = list(self.functions.keys())

        func_listbox = tk.Listbox(func_frame, height=6, selectmode="single")
        func_listbox.pack(pady=5, fill="x")

        for func_name in function_list:
            func_listbox.insert(tk.END, func_name)

        func_listbox.selection_set(0)
        self.selected_func_name = function_list[0]

        def on_func_select(event):
            selection = func_listbox.curselection()
            if selection:
                self.selected_func_name = function_list[selection[0]]

        func_listbox.bind('<<ListboxSelect>>', on_func_select)

        # Параметры интегрирования
        params_frame = ttk.LabelFrame(self.integration_tab, text="Параметры")
        params_frame.pack(pady=5, padx=10, fill="x")

        ttk.Label(params_frame, text="Нижний предел (a):").grid(row=0, column=0, padx=5, pady=5)
        self.integral_a = ttk.Entry(params_frame, width=15)
        self.integral_a.grid(row=0, column=1, padx=5, pady=5)
        self.integral_a.insert(0, "0")

        ttk.Label(params_frame, text="Верхний предел (b):").grid(row=0, column=2, padx=5, pady=5)
        self.integral_b = ttk.Entry(params_frame, width=15)
        self.integral_b.grid(row=0, column=3, padx=5, pady=5)
        self.integral_b.insert(0, "2")

        ttk.Label(params_frame, text="Шагов (n):").grid(row=1, column=0, padx=5, pady=5)
        self.integral_n = ttk.Entry(params_frame, width=15)
        self.integral_n.grid(row=1, column=1, padx=5, pady=5)
        self.integral_n.insert(0, "1000")

        calc_btn = ttk.Button(
            self.integration_tab,
            text="Вычислить интеграл",
            command=self.calculate_integral
        )
        calc_btn.pack(pady=10)

        self.integral_result_label = ttk.Label(
            self.integration_tab,
            text="Результат: ",
            font=("Arial", 13)
        )
        self.integral_result_label.pack(pady=5)

    def calculate_integral(self):
        try:
            func_name = self.selected_func_name
            func = self.functions[func_name]

            a = self.get_float_from_entry(self.integral_a, "нижний предел")
            b = self.get_float_from_entry(self.integral_b, "верхний предел")
            n = int(self.get_float_from_entry(self.integral_n, "количество шагов"))

            if a >= b:
                raise ValueError("Нижний предел должен быть меньше верхнего")

            result = self.calculator.integration.IntegrateOperation(func, a, b, n)
            self.integral_result_label.config(text=f"Результат: ∫ = {result}")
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
            width=70,
            height=18,
            state="disabled",
            wrap="word"
        )
        self.history_text.pack(pady=10, padx=10, fill="both", expand=True)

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
        """Обновляет отображение истории"""
        try:
            self.history_text.config(state="normal")
            self.history_text.delete("1.0", tk.END)

            records = self.calculator.get_history()

            if not records:
                self.history_text.insert(tk.END, "История пока пустая.")
            else:
                for index, record in enumerate(records, start=1):
                    category = record.get('category', 'Неизвестно')
                    expression = record.get('expression', '')
                    result = record.get('result', '')
                    line = f"{index}. [{category}] {expression} = {result}\n"
                    self.history_text.insert(tk.END, line)

            self.history_text.config(state="disabled")
        except Exception as e:
            self.history_text.config(state="normal")
            self.history_text.delete("1.0", tk.END)
            self.history_text.insert(tk.END, f"Ошибка при загрузке истории: {str(e)}")
            self.history_text.config(state="disabled")

    def clear_history(self):
        self.calculator.clear_history()
        self.update_history()
        messagebox.showinfo("История", "История очищена.")

    # ---------- ПОЛЬЗОВАТЕЛЬСКАЯ ВКЛАДКА ----------

    def create_custom_tab(self):
        title = ttk.Label(
            self.custom_tab,
            text="Пользовательская вкладка",
            font=("Arial", 16)
        )
        title.pack(pady=20)

        info_label = ttk.Label(
            self.custom_tab,
            text="Эта вкладка предназначена для ваших собственных функций",
            font=("Arial", 12),
            foreground="gray"
        )
        info_label.pack(pady=10)

        example_frame = ttk.LabelFrame(self.custom_tab, text="Пример пользовательской функции")
        example_frame.pack(pady=10, padx=10, fill="x")

        ttk.Label(example_frame, text="Значение:").pack(side="left", padx=5)
        self.custom_entry = ttk.Entry(example_frame, width=15)
        self.custom_entry.pack(side="left", padx=5)

        def on_custom_calc():
            try:
                value = self.get_float_from_entry(self.custom_entry, "значение")
                result = value ** 2
                self.custom_result_label.config(text=f"Результат: {value}² = {result}")

                self.calculator._history.add_records(
                    category="Пользовательская",
                    operation=f"{value}²",
                    result=result
                )
                self.update_history()
            except Exception as e:
                messagebox.showerror("Ошибка", str(e))

        self.custom_button = ttk.Button(
            example_frame,
            text="Вычислить (возведение в квадрат)",
            command=on_custom_calc
        )
        self.custom_button.pack(side="left", padx=5)

        self.custom_result_label = ttk.Label(
            self.custom_tab,
            text="Результат: ",
            font=("Arial", 12)
        )
        self.custom_result_label.pack(pady=10)

        note_label = ttk.Label(
            self.custom_tab,
            text="Примечание: вы можете модифицировать эту вкладку в методе create_custom_tab()",
            font=("Arial", 9),
            foreground="gray"
        )
        note_label.pack(pady=10)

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