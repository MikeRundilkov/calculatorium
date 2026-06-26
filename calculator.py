import math
import matplotlib.pyplot as plt
import numpy as np


class History:
    def __init__(self):
        self._history = []

    def add_records(self, category, operation, result):
        self._history.append({'category': category, 'expression': operation, 'result': result})

    def show(self):
        if not self._history:
            print('История пуста')
            return

        for record in self._history:
            cat = record['category']
            op = record['expression']
            res = record['result']
            print(f'{cat}: {op} = {res}')

    def clear(self):
        self._history = []

    def get_records(self):
        return self._history


class BasedCalculator:
    def __init__(self, history):
        self._history = history

    def add(self, a, b):
        result = a + b
        self._history.add_records(category='Арифметика', operation=f'{a} + {b}', result=result)
        return result

    def subtract(self, a, b):
        result = a - b
        self._history.add_records(category='Арифметика', operation=f'{a} - {b}', result=result)
        return result

    def multiply(self, a, b):
        result = a * b
        self._history.add_records(category='Арифметика', operation=f'{a} * {b}', result=result)
        return result

    def divide(self, a, b):
        if b == 0:
            error = 'Ошибка деление на ноль'
            self._history.add_records(category='Арифметика', operation=f'{a} / {b}', result=error)
            return error
        result = a / b
        self._history.add_records(category='Арифметика', operation=f'{a} / {b}', result=result)
        return result

    # Сохраняем старые методы для обратной совместимости
    def AddOperation(self, a, b):
        return self.add(a, b)

    def MinusOperation(self, a, b):
        return self.subtract(a, b)

    def UmnohOperation(self, a, b):
        return self.multiply(a, b)

    def DeleniaOperation(self, a, b):
        return self.divide(a, b)


class Trigonometria:
    def __init__(self, history):
        self._history = history
        self.angle_mode = "degrees"  # Добавляем поддержку режимов угла

    def sin(self, angle):
        if self.angle_mode == "degrees":
            radians = math.radians(angle)
        else:
            radians = angle
        result = math.sin(radians)
        self._history.add_records(category='Тригонометрия', operation=f'sin({angle}{"°" if self.angle_mode == "degrees" else " rad"})', result=result)
        return result

    def cos(self, angle):
        if self.angle_mode == "degrees":
            radians = math.radians(angle)
        else:
            radians = angle
        result = math.cos(radians)
        self._history.add_records(category='Тригонометрия', operation=f'cos({angle}{"°" if self.angle_mode == "degrees" else " rad"})', result=result)
        return result

    def tan(self, angle):
        if self.angle_mode == "degrees":
            radians = math.radians(angle)
        else:
            radians = angle
        result = math.tan(radians)
        self._history.add_records(category='Тригонометрия', operation=f'tan({angle}{"°" if self.angle_mode == "degrees" else " rad"})', result=result)
        return result

    def asin(self, value):
        radians = math.asin(value)
        result = math.degrees(radians)
        self._history.add_records(category='Тригонометрия', operation=f'asin({value})', result=result)
        return result

    def acos(self, value):
        radians = math.acos(value)
        result = math.degrees(radians)
        self._history.add_records(category='Тригонометрия', operation=f'acos({value})', result=result)
        return result

    def atan(self, value):
        radians = math.atan(value)
        result = math.degrees(radians)
        self._history.add_records(category='Тригонометрия', operation=f'atan({value})', result=result)
        return result


class GraphCalculator:

    def __init__(self):
        pass

    def plot_expression(self, expression, x_min=-10, x_max=10):
        x = np.linspace(x_min, x_max, 1000)

        allowed_names = {
            "x": x,
            "sin": np.sin,
            "cos": np.cos,
            "tan": np.tan,
            "sqrt": np.sqrt,
            "pi": np.pi,
        }

        try:
            y = eval(expression, {"__builtins__": None}, allowed_names)

            plt.figure(figsize=(8, 5))
            plt.plot(x, y, label=f"y = {expression}", color="blue", linewidth=2)

            plt.axhline(0, color="black", linewidth=0.5, linestyle="--")
            plt.axvline(0, color="black", linewidth=0.5, linestyle="--")

            plt.title(f"График функции y = {expression}")
            plt.xlabel("X")
            plt.ylabel("Y")
            plt.grid(True, linestyle=":", alpha=0.6)
            plt.legend()

            plt.show()

        except Exception as e:
            print(f"Ошибка при синтаксическом анализе формулы '{expression}': {e}")


class MatrixCalc(BasedCalculator):
    def __init__(self, history):
        super().__init__(history)

    def _get_dimensions(self, matrix):
        return len(matrix), len(matrix[0])

    def MatrixAdd(self, A, B):
        if self._get_dimensions(A) != self._get_dimensions(B):
            return "Ошибка: матрицы должны быть одинакового размера"

        result = [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

        self._history.add_records(category="Матрицы", operation=f"{A} + {B}", result=result)
        return result

    def MatrixMinus(self, A, B):
        if self._get_dimensions(A) != self._get_dimensions(B):
            return "Ошибка: матрицы должны быть одинакового размера"

        result = [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

        self._history.add_records(category="Матрицы", operation=f"{A} - {B}", result=result)
        return result

    def MatrixUmn(self, A, B):
        rows_A, cols_A = self._get_dimensions(A)
        rows_B, cols_B = self._get_dimensions(B)

        if cols_A != rows_B:
            return "Ошибка: число столбцов матрицы A должно быть равно числу строк матрицы B"

        result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]

        for i in range(rows_A):
            for j in range(cols_B):
                for k in range(cols_A):
                    result[i][j] += A[i][k] * B[k][j]

        self._history.add_records(category="Матрицы", operation=f"{A} * {B}", result=result)
        return result

    def MatrixDel(self, A, b):
        if b == 0:
            return "Ошибка: деление матрицы на ноль"

        result = [[A[i][j] / b for j in range(len(A[0]))] for i in range(len(A))]
        self._history.add_records(category="Матрицы", operation=f"{A} / {b}", result=result)
        return result


class IntegrationCalculator:
    def __init__(self, history):
        self._history = history

    def IntegrateOperation(self, func, a, b, n=1000):
        if n <= 0:
            raise ValueError("Количество шагов разбиения должно быть больше нуля!")

        h = (b - a) / n
        total = 0.5 * (func(a) + func(b))
        for i in range(1, n):
            total += func(a + i * h)

        result = total * h
        func_name = getattr(func, '__name__', 'f(x)')
        self._history.add_records(
            category="Интегрирование",
            operation=f"∫ от {a} до {b} для {func_name} (n={n})",
            result=result
        )
        return result


    def func1(self, x):
        return x ** 2 + 3 * x

    def func2(self,x):
        return x ** 2 + 3 * x + 1

    def func3(self,x):
        return x ** 3 - 2 * x + 5

    def func4(self,x):
        return math.sin(x) + math.cos(x)

    def func5(self,x):
        return 2 * x ** 2 - 4 * x + 1

    def square(self,x):
        return x ** 2

    def sine(self,x):
        return math.sin(x)

    def exp_plus_x(self,x):
        return math.exp(x) + x

    def linear(self,x):
        return 3 * x + 1

    def polynomial(self,x):
        return x ** 4 - 2 * x ** 3 + 3 * x ** 2 - 4 * x + 5


class EngineeringCalculator:
    def __init__(self):
        self._history = History()
        self.arithmetic = BasedCalculator(self._history)
        self.trigonometry = Trigonometria(self._history)
        self.graphic = GraphCalculator()
        self.matrix = MatrixCalc(self._history)
        self.integration = IntegrationCalculator(self._history)

    def show_history(self):
        self._history.show()

    def get_history(self):
        return self._history.get_records()

    def clear_history(self):
        self._history.clear()