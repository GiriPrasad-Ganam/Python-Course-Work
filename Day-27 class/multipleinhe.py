#multiple inheritance:


class whatappsv1:       #parent class 1
    def message(self):                          #
        print('you can send a message')         #
                                                #Multiple parents
class whatappsv2:       #parent class 2         #
    def audiocall(self):                        #
        print('you can call to the people')

class whatappsv3(whatappsv1,whatappsv2):   #single child class
    def videocall(self):
        print('you can video call to the people')

print('----------------------user1----------------------')
user1 = whatappsv1()
user1.message()

print('----------------------user2----------------------')
user2 = whatappsv2()
user2.audiocall()


print('----------------------user3----------------------')
user3 = whatappsv3()
user3.message()
user3.audiocall()
user3.videocall()


'''
----------------------user1----------------------
you can send a message
----------------------user2----------------------
you can call to the people
----------------------user3----------------------
you can send a message
you can call to the people
you can video call to the people

'''
