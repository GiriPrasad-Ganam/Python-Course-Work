#Polymorphism
#----------------------------------------------------------------

#1) same method but different behaviour.


# class Hotstar():
#     def __init__(self):
#         print('welcome to the hotstar'.center(50,'-'))
#     def login(self):
#         print('you can login to hotstar')
#     def search(self):
#         print('you can search')
#     def history(self):
#         print('you can see the history')
#     def setting(self):
#         print('you do setting')

#     def ads(self):                          #Each class have same method but 
#         print('Ads wiil run')               #different behaviour(like ads, quality, videos, device)
#     def quality(self):
#         print('Quality will be low')
#     def videos(self):
#         print('you have only limited access')
#     def device(self):
#         print('limited access multiple devices')
# class premiumHotstar(Hotstar):
#     def __init__(self):
#         print('welcome to the premium hotstar'.center(50,'-')) 
#     def ads(self):
#         print("Ads willn't run")
#     def quality(self):
#         print('Quality will be high')
#     def videos(self):
#         print('you have access everything')
#     def device(self):
#         print('you access multiple devices')


# user1 = Hotstar()

# user1.login()
# user1.search()
# user1.history()
# user1.setting()
# user1.ads()
# user1.quality()
# user1.videos()
# user1.device()


# user2 = premiumHotstar()
# user2.login()
# user2.search()
# user2.history()
# user2.setting()
# user2.ads()
# user2.quality()
# user2.videos()
# user2.device()

'''
--------------welcome to the hotstar--------------
you can login to hotstar
you can search
you can see the history
you do setting
Ads wiil run
Quality will be low
you have only limited access
limited access multiple devices
----------welcome to the premium hotstar----------
you can login to hotstar
you can search
you can see the history       // give different output which mean overriding the output  
you do setting
Ads willn't run
Quality will be high
you have access everything
you access multiple devices

'''


#Operator overloading :
#-------------------------------------------------------------
#
#Operator overloading means using the same operator for different types of operations.
'''
same operator but working different type of operations

print(10 + 20)
print("Hello " + "World")
print([10, 20] + [30, 40])

over
'''


class Number:
    def __init__(self,n):
        self.n = n

    def __add__(self, other):
        return self.n + other.n

    def __sub__(self, other):
        return self.n - other.n

    def __mul__(self, other):
            return self.n * other.n

    def __truediv__(self, other):
            return self.n + other.n

    def __lt__(self, other):
                return self.n < other.n

    def __gt__(self, other):
                return self.n > other.n

    def __eq__(self, other):
                return self.n == other.n

    def __ne__(self, value):
            return self.n != value.n

    # def __str__(self):
    #         return self

num1 = Number(10)
num2 = Number(20)



print(num1+num2)
print(num1-num2)
print(num1*num2)
print(num1/num2)
print(num1<num2)
print(num1>num2)
print(num1==num2)
print(num1!=num2)



'''
30
-10
200
30
True
False
False
True
'''



