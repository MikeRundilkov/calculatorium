from Calclib import EngineeringCalc
y = EngineeringCalc()
while(True):
    x = input("введите операцию: /,*,-,+,^,sqrt,sqrt^,sin,cos,tan,cot,inrad,indegree,asin,acos,atan,acot,log,ln,e^,log_ \nВведите history чтобы получить историю операций или clear, чтобы её стереть\n")
    match x:
        case "history":
            with open("history.txt", "r", encoding="utf-8") as file:
                try:
                    lines = file.readlines()
                    print(lines[-1])
                except IndexError:
                    print("")
            y.showhistory(1)
        case "clear":
            with open("history.txt", "w", encoding="utf-8") as file:
                file.write("")
            y.clearhist()
        case _:
            y.writeinto(x)