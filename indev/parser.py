
x=input("введите ваш запрос")
# x=1/2+(5352-5442*1444)^223
# x=1425455y, x=134-124-y
#
#
#
#
class Analyze:
    def __init__(self):
        pass
    def start(self,x):
        pass
    def brackets(self,x):
        amountl = x.count("(")
        amountr = x.count(")")
        if not amountl == amountr :
            return False
        else:
            return
    def equation(self,x):
        amount = x.count("=")
        