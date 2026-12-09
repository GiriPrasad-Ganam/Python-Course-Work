#hierarchical inheritance:

# class whatappsv1:       #one parent class 
#     def message(self):                          #
#         print('you can send a message')         #
#                                                 #
# class whatappsv2(whatappsv1):       #child class 1         #
#     def audiocall(self):                        #
#         print('you can call to the people')

# class whatappsv3(whatappsv1):   #child class 2
#     def videocall(self):
#         print('you can video call to the people')

# print('----------------------user1----------------------')
# user1 = whatappsv1()
# user1.message()

# print('----------------------user2----------------------')
# user2 = whatappsv2()
# user2.message()
# user2.audiocall()


# print('----------------------user3----------------------')
# user3 = whatappsv3()
# user3.message()
# user3.videocall()

'''
----------------------user1----------------------
you can send a message
----------------------user2----------------------
you can send a message
you can call to the people
----------------------user3----------------------
you can send a message
you can video call to the people

'''

