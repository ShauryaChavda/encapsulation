class computer:
    def __init__(self):
        self.__maxp= 999
    def sell(self):
        print("selling computer at ",self.__maxp)
    def setMaxp(self,price):
        self.__maxp=price
a=computer()
a.sell()
a.__maxp=1111
a.sell()
a.setMaxp(1111)
a.sell()