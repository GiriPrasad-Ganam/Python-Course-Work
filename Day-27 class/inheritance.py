'''
------------------------------------------------------
Inheritance:
------------------------------------------------------
'''

# single Inheritance
# whatapps versions

# class whatappsv1:       #parent class
#     def message(self):
#         print('you can send a message')

# class whatappsv2(whatappsv1): #extract the properities 
#     def audiocall(self):        #child class
#         print('you can call to the people')

# print('----------------------user1----------------------')
# user1 = whatappsv1()

# user1.message()

# print('----------------------user2----------------------')
# user2 = whatappsv2()
# user2.message()
# user2.audiocall()

'''

----------------------user1----------------------
you can send a message
----------------------user2----------------------
you can send a message
you can call to the people
'''




'''
--------------------------------------------------------------
'''
#mutiple inheritance:
#-----------------------------------------

class whatappsv1:
    def status(self):
        print('you can uload the images and video as status for 24hrs')


class whatappsv2(whatappsv1):
    def status(self):
        print('you can react/ reply to the status')

class whatappsv3(whatappsv2, whatappsv1):
    def status(self):
        whatappsv1.status(self)
        whatappsv2.status(self)
        print('you can text / comment to the status')


print('-----------------user1-----------')

user1 = whatappsv1()
user1.status()

print('-----------------user2-----------')

user2 = whatappsv2()
user2.status()

print('-----------------user3-----------')

user3 = whatappsv3()
user3.status()


'''
-----------------user1-----------
you can uload the images and video as status for 24hrs             
-----------------user2-----------
you can react/ reply to the status
-----------------user3-----------
you can uload the images and video as status for 24hrs
you can react/ reply to the status
you can text / comment to the status
'''







