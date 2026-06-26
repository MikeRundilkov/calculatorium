import math
import matplotlib.pyplot as plt
import numpy as np


class History:
    def __init__(self):
        self._history = []

    def add_records(self, category, operation, result):
        self._history.append({'category': category, 'operation': operation, 'result': result})

    def show(self):
        if not self._history:
            print('История пуста')
            return

        for record in self._history:
            cat = record['category']
            op = record['operation']
            res = record['result']
            print(f'{cat}: {op} = {res}')

    def clear(self):
        self._history = []


class BasedCalculator:
    def __init__(self, history):
        self._history = history

    def AddOperation(self, a, b):
        result = a + b
        self._history.add_records(category='Арифметика', operation=f'{a} + {b}', result=result)
        return result

    def MinusOperation(self, a, b):
        result = a - b
        self._history.add_records(category='Арифметика', operation=f'{a} - {b}', result=result)
        return result

    def UmnohOperation(self, a, b):
        result = a * b
        self._history.add_records(category='Арифметика', operation=f'{a} * {b}', result=result)
        return result

    def DeleniaOperation(self, a, b):
        if b == 0:
            error = 'Ошибка деление на ноль'
            self._history.add_records(category='Арифметика', operation=f'{a} / {b}', result=error)
            return error
        result = a / b
        self._history.add_records(category='Арифметика', operation=f'{a} / {b}', result=result)
        return result


class Trigonometria:
    def __init__(self, history):
        self._history = history

    def sin(self, degrees):
        radians = math.radians(degrees)
        result = math.sin(radians)
        self._history.add_records(category='Тригонометрия', operation=f'sin({degrees}°)', result=result)
        return result

    def cos(self, degrees):
        radians = math.radians(degrees)
        result = math.cos(radians)
        self._history.add_records(category='Тригонометрия', operation=f'cos({degrees}°)', result=result)
        return result

    def tan(self, degrees):
        radians = math.radians(degrees)
        result = math.tan(radians)
        self._history.add_records(category='Тригонометрия', operation=f'tan({degrees}°)', result=result)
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

    def plot_expression(self, expression, x_min=-10, x_max=10):  # Она принимает текст формулы (например, 'x**2') в переменную expression. Параметры x_min и x_max задают границы графика по горизонтали
        x = np.linspace(x_min, x_max, 1000)  # Функция linspace создает массив точек для оси X.

        # Словарь разрешенных функций и переменных для безопасности eval
        allowed_names = {
            "x": x,
            "sin": np.sin,
            "cos": np.cos,
            "tan": np.tan,
            "sqrt": np.sqrt,
            "pi": np.pi,
        }

        try:

            y = eval(expression, {"__builtins__": None},
                     allowed_names)  # Превращает текстовую строку с формулой в реальный математический расчет и находит значения для оси Y

            plt.figure(figsize=(8, 5))  # Параметр figsize=(8, 5) указывает ширину и высоту окна в условных дюймах.
            plt.plot(x, y, label=f"y = {expression}", color="blue",
                     linewidth=2)  # Соединяет все точки x и y линиями, по сути рисуя сам график

            # Добавляем оси координат (крест по центру)
            plt.axhline(0, color="black", linewidth=0.5, linestyle="--")
            plt.axvline(0, color="black", linewidth=0.5, linestyle="--")

            # Названия и сетка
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
    def get_history(self):
        return self._history

def func1(x):
    return x ** 2 + 3 * x

def func2(x):
    return x ** 2 + 3 * x + 1

def func3(x):
    return x ** 3 - 2 * x + 5

def func4(x):
    return math.sin(x) + math.cos(x)

def func5(x):
    return 2 * x ** 2 - 4 * x + 1

def square(x):
    return x ** 2

def sine(x):
    return math.sin(x)

def exp_plus_x(x):
    return math.exp(x) + x

def linear(x):
    return 3 * x + 1


def polynomial(x):
    return x ** 4 - 2 * x ** 3 + 3 * x ** 2 - 4 * x + 5


class EngineeringCalculator:
    def __init__(self):
        self._history = History()
        self.arithmetic = BasedCalculator(self._history)
        self.trigonometria = Trigonometria(self._history)
        self.graphic = GraphCalculator()
        self.matrix = MatrixCalc(self._history)
        self.integration = IntegrationCalculator(self._history)

    def show_history(self):
        self._history.show()


# history = History()
# calc1 = BasedCalculator(history)
# calc2 = Trigonometria(history)
# calc3 = GraphCalculator()
#
# print("Обычный калькулятор\n")
# print("Сложение", calc1.AddOperation(10, 5))
# print("Вычитание", calc1.MinusOperation(10, 5))
# print("Умножение", calc1.UmnohOperation(10, 5))
# print("Деление", calc1.DeleniaOperation(10, 5))
# print("Деление на 0", calc1.DeleniaOperation(10, 0))
# print("\n")
#
# print("Тригонометрия\n")
# print("Синус 30°:", f"{calc2.sin(30):.1f}")
# print("Косинус 90°:", f"{calc2.cos(90):.1f}")
# print("Тангенс 45°:", f"{calc2.tan(45):.1f}")
# print("Арксинус 90°:", f"{calc2.asin(0.5):.1f}")
# print("Арккосинус 60°:", f"{calc2.acos(0.5):.1f}")
# print("Арктангенс 30°:", f"{calc2.atan(1):.1f}")
# print("\n")
#
# print("История операций\n")
# history.show()
# print('\n')
# print("График\n")
# calc3.plot_expression('sqrt((2*pi)**2 - x**2)')
try:
    x=float(input("введите первое число\n"))
    y=float(input("введите второе число\n"))

    calc1 = EngineeringCalculator()
    calc1.arithmetic.AddOperation(x, y)
    calc1.arithmetic.MinusOperation(x, y)
    calc1.arithmetic.DeleniaOperation(x, y)
    calc1.arithmetic.UmnohOperation(x, y)
    calc1.trigonometria.cos(60)
    matrix_A = [[1, 2], [3, 4]]
    matrix_B = [[5, 6], [7, 8]]
    calc1.matrix.MatrixAdd(matrix_A, matrix_B)
    calc1.matrix.MatrixUmn(matrix_A, matrix_B)
    calc1.integration.IntegrateOperation(func2, 0, 2)
    calc1.integration.IntegrateOperation(func3, -1, 2)
    calc1.integration.IntegrateOperation(func4, 0, math.pi, n=5000)
    calc1.integration.IntegrateOperation(func5, -1, 3)
    calc1.graphic.plot_expression(input("введите вашу формулу\n"))
    print('История всех операция\n')
    calc1.show_history()
except:
    print("Ошибка ввода!")
