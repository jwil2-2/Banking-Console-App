# Class to keep up with user transactions in bank app
from decimal import Decimal

class Transaction:

    #constructor for initialization of a transaction
    def __init__(self, tranType, amount) :
        self.__tranType = tranType
        self.__amount = Decimal(str(amount))

    #method for encapsulation and returning transaction type
    def getTranType(self):
        return self.__tranType
    
    #method for encapsulation and returning amount
    def getAmount(self):
        return self.__amount