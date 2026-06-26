import math

with open("history.txt", "w", encoding="utf-8") as file:
    file.write("")

class BasicCalc:

    def __init__(self,history):
        self.history = history

    def Add(self,a,b):
        result = a + b
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(f"{a}+{b}={result}\n")
        self.history.add_history(category="Арифметика",operation=f"{a}+{b}",result=result)
        return result

    def Extract(self,a,b):
        result = a - b
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(f"{a}-{b}={result}\n")
        self.history.add_history(category="Арифметика", operation=f"{a}+{b}", result=result)
        return result

    def Multiply(self,a,b):
        result = a * b
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(f"{a}*{b}={result}\n")
        self.history.add_history(category="Арифметика", operation=f"{a}+{b}", result=result)
        return result

    def Divide(self,a,b):
        try:
            result = a/b
        except ZeroDivisionError:
            result = "inf"
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(f"{a}/{b}={result}\n")
        self.history.add_history(category="Арифметика",operation=f"{a}+{b}",result=result)
        return result
class trigCalc:

    def __init__(self,history):
        self.history = history

    def Sin(self,a):
        result = math.sin(a)
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(f"sin{a}={result}\n")
        self.history.add_history(category="Тригонометрия", operation=f"sin{a}", result=result)
        return result

    def Cos(self,a):
        result = math.cos(a)
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(f"cos{a}={result}\n")
        self.history.add_history(category="Тригонометрия", operation=f"cos{a}", result=result)
        return result

    def Tan(self,a,b):
        if (b == "-"):
            result = math.tan(a) ** -1
            with open("history.txt", "a", encoding="utf-8") as file:
                file.write(f"cot{a}={result}\n")
            self.history.add_history(category="Тригонометрия", operation=f"cot{a}", result=result)
        elif (b == "+"):
            result = math.tan(a) ** 1
            with open("history.txt", "a", encoding="utf-8") as file:
                file.write(f"tan{a}={result}\n")
            self.history.add_history(category="Тригонометрия", operation=f"tan{a}", result=result)
        return result

    def Rad(self,a,b):
        if (b == "+"):
            result = math.radians(a)
            with open("history.txt", "a", encoding="utf-8") as file:
                file.write(f"{a}°->{result}rad\n")
                self.history.add_history(category="Тригонометрия", operation=f"{a}°", result=result)
        elif (b== "-"):
            result = math.degrees(a)
            with open("history.txt", "a", encoding="utf-8") as file:
                file.write(f"{a}rad->{result}°\n")
            self.history.add_history(category="Тригонометрия", operation=f"{a}rad", result=result)
        return result

    def aTan(self,a,b):
        if(b == "+"):
            result = math.atan(a)
            with open("history.txt", "a", encoding="utf-8") as file:
                file.write(f"atan{a}={result}\n")
            self.history.add_history(category="Тригонометрия", operation=f"atan{a}", result=result)
        elif(b == "-"):
            result = math.pi - math.atan(a)
            with open("history.txt", "a", encoding="utf-8") as file:
                file.write(f"acot{a}={result}\n")
            self.history.add_history(category="Тригонометрия", operation=f"acot{a}", result=result)
        return result
    def aCos(self,a):
        result = math.acos(a)
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(f"acos{a}={result}\n")
        self.history.add_history(category="Тригонометрия", operation=f"acos{a}", result=result)
        return result
    def aSin(self,a):
        result = math.asin(a)
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(f"asin{a}={result}\n")
        self.history.add_history(category="Тригонометрия", operation=f"asin{a}", result=result)
        return result
class powerCalc:

    def __init__(self,history):
        self.history =history

    def Root(self,a,b):
        result = a**(1/b)
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(f"{b}√{a}={result}\n")
        self.history.add_history(category="Степени", operation=f"{b}√{a}", result=result)
        return result

    def Power(self,a,b):
        result = a**b
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(f"{a}^{b}={result}\n")
        self.history.add_history(category="Степени", operation=f"{a}^{b}", result=result)
        return result
    def Log(self,a,b):
        result = math.log(a,b)
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(f"log({b}){a}={result}\n")
        self.history.add_history(category="Степени", operation=f"log({b}){a}", result=result)
        return result
class History:
    def __init__(self):
        self.history = []
    def add_history(self,category,operation,result):
        self.history.append({"category":category,"operation":operation,"result":result})
    def clear(self):
        self.history = []
    def show(self, number):
        if number <= 0:
            print("Количество должно быть положительным")
            return
        if number > len(self.history):
            number = len(self.history)
        for i in range(len(self.history) - number, len(self.history)):
            entry = self.history[i]
            print(f"{entry['operation']} = {entry['result']}")
class EngineeringCalc:
    def __init__(self):
        self.__history = History()
        self.arithmetic = BasicCalc(self.__history)
        self.trigonometric = trigCalc(self.__history)
        self.powerings = powerCalc(self.__history)

    def showhistory(self,b):
        self.__history.show(b)

    def clearhist(self):
        self.__history.clear()

    def writeinto(self, x, a, b):
        match x:
            case "/" | "*" | "-" | "+":
                try:
                    match x:
                        case "/":
                            print(self.arithmetic.Divide(a, b))
                        case "*":
                            print(self.arithmetic.Multiply(a, b))
                        case "-":
                            print(self.arithmetic.Extract(a, b))
                        case "+":
                            print(self.arithmetic.Add(a, b))
                except ValueError:
                    print("введено не число!")
            case "sin" | "cos" | "tan" | "cot" | "asin" | "acos" | "atan" | "acot" | "inrad" | "indegree":
                try:
                    match x:
                        case "sin":
                            print(self.trigonometric.Sin(a))
                        case "cos":
                            print(self.trigonometric.Cos(a))
                        case "tan":
                            print(self.trigonometric.Tan(a, "+"))
                        case "cot":
                            print(self.trigonometric.Tan(a, "-"))
                        case "asin":
                            print(self.trigonometric.aSin(a))
                        case "acos":
                            print(self.trigonometric.aCos(a))
                        case "atan":
                            print(self.trigonometric.aTan(a, "+"))
                        case "acot":
                            print(self.trigonometric.aTan(a, "-"))
                        case "inrad":
                            print(self.trigonometric.Rad(a, "+"))
                        case "indegree":
                            print(self.trigonometric.Rad(a, "-"))
                except ValueError:
                    print("введено не число!")
            case "^" | "sqrt" | "sqrt^" | "log" | "ln" | "log_" | "e^":
                try:
                    match x:
                        case "^":
                            print(self.powerings.Power(a, b))
                        case "sqrt":
                            print(self.powerings.Root(a, 2))
                        case "sqrt^":
                            print(self.powerings.Root(a, b))
                        case "log":
                            print(self.powerings.Log(a, 2))
                        case "ln":
                            print(self.powerings.Log(a, math.e))
                        case "log_":
                            print(self.powerings.Log(a, b))
                        case "e^":
                            print(self.powerings.Power(math.e, a))

                except ValueError:
                    print("введено не число!")
            case _:
                print("неизвестная операция")
