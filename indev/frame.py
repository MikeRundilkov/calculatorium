#y = 2314
#y = x
#y = x*sin(x)
import tkinter as tk
from Graphics import GraphCalculator
root = tk.Tk()
root.title("Проверка")
root.geometry("400x300")

class GifPlayer:
    def __init__(self, root, path):
        self.root = root
        self.frames = []
        self.frame_index = 0

        # Загружаем все кадры из гифки
        try:
            while True:
                frame = tk.PhotoImage(file=path, format=f"gif -index {len(self.frames)}")
                self.frames.append(frame)
        except tk.TclError:
            pass  # Цикл завершится, когда кадры закончатся

        # Создаем Label для вывода изображения
        self.label = tk.Label(root)
        self.label.pack()

        if self.frames:
            self.animate(0)

    def animate(self, index):
        self.frame_index = index
        frame = self.frames[self.frame_index]
        self.label.config(image=frame)

        # Получаем задержку следующего кадра (здесь примерная скорость 100 мс)
        # Для точной задержки каждого кадра потребуются дополнительные методы
        self.root.after(100, self.animate, (self.frame_index + 1) % len(self.frames))

gif = GifPlayer(root, "inertia.gif")

x = GraphCalculator()
label = tk.Label(root,text="введите вашу функцию",font=("Arial", 16, "bold"),fg="red")
entry = tk.Entry(root, width=30, font=("Arial", 12))
entry.pack(pady=10)
def get_text():
    user_input = entry.get()
    entry.delete(0, tk.END)
    x.plot_expression(user_input)
button = tk.Button(root, text="Отправить", command=get_text, width=15)
button.pack(pady=10)

root.mainloop()