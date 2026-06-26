import matplotlib.pyplot as plt
import numpy as np

class GraphCalculator:

    def __init__(self):
        pass

    def plot_expression(self, expression, x_min=-10,
                        x_max=10):  # Она принимает текст формулы (например, 'x**2') в переменную expression. Параметры x_min и x_max задают границы графика по горизонтали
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