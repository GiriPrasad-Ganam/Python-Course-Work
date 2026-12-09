'''
Abstraction means hiding the internal implementation details 
and showing only the essential features to the user.


Abstraction helps us:
- Hide unnecessary implementation details.
- Show only required functionality.
- Reduce complexity for users of a class.
- Define a common structure for related classes.


'''


from abc import ABC, abstractmethod

'''
ABC – Used as a base class for abstract classes.

@abstractmethod – Defines a method that child classes must implement.
'''

class Phonepay(ABC):
    def input(self):
        print("scan QR/ Mobile number you need give")
    def amount(self):
        print("enter the amount")
    def pinno(self):
        print("enter the pin number")
    @abstractmethod         #you defined this in class which child class definite implement this method
    def transaction(self):  # we cannot see what happening internally but it is implement child class
        pass
    def status(self):
        print('transaction done')


class HDFC(Phonepay):
    def transaction(self):
        print('transaction through HDFC')


class SBI(Phonepay):
    def transaction(self):
        print('transaction through SBI')


class UNION(Phonepay):
    def transaction(self):
        print('transaction through UNION')


user1 = HDFC()
user1.input()
user1.amount()
user1.pinno()
user1.transaction()
user1.status()

user2 = SBI()
user2.input()
user2.amount()
user2.pinno()
user2.transaction()
user2.status()


user3 = UNION()
user3.input()
user3.amount()
user3.pinno()
user3.transaction()
user3.status()


'''
scan QR/ Mobile number you need give
enter the amount
enter the pin number
transaction through HDFC
transaction done

scan QR/ Mobile number you need give
enter the amount
enter the pin number
transaction through SBI
transaction done

scan QR/ Mobile number you need give
enter the amount
enter the pin number
transaction through UNION
transaction done

'''
