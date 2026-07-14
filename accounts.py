
from decimal import Decimal
from user import User
from transaction import Transaction

#Class for creation of account objects
#including associated userId so that each account is connected back to a user
class Account() :

    #gloabal counter for account Id numbers
    idCounter = 1

    #Initialize account
    def __init__(self, user: User, balance: float, accountType) :

        #Storage of account id, balance, account type, associated user id, and creation and storage of empty transaction list
        self.__accountId = Account.idCounter
        self.__balance = Decimal("0.00")
        self.__accountType = accountType
        self.__userId = user.getUserId()

        self.__transactions = []

        #increment of counter for unique account ids across user session
        Account.idCounter += 1
    
    #method for encapsulation and returning balance
    def getBalance(self) :
        return self.__balance
    
    #pmethod for encapsulation and setting balance
    def setBalance(self, amount) :
        self.__balance += amount
    
    #method for encapsulation and returning account type
    def getAccType(self) :
        return self.__accountType
    
    #method for returning userId of account
    def getUserId(self) :
        return self.__userId
    
    #method for encapsulation and addition of transactions to the account in use
    def addTransaction(self, transaction) :
        self.__transactions.append(transaction)
    
    #mthod for encapsulation and return of transaction list to be shown to the user
    def getTransactions(self) :
        return self.__transactions
    
    #method for encapsulation and showcase of current account details
    def getAccountDetails(self):
        return {
            "Account ID": self.__accountId,
            "Account Type": self.__accountType,
            "User ID": self.__userId,
            "Balance": self.__balance,
            "Transactions": self.__transactions,
        }
    
    
    

    
   