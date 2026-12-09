#hybrid inheritance:
#-----------------------------------------

class whatappsv1:       #parent class
    def message(self):
        print('you can send a message')

class whatappsv2(whatappsv1): #extract the properities 
    def audiocall(self):        #child class
        print('you can call to the people')

class whatappsv3(whatappsv2):   #grand child class
    def videocall(self):
        print('you can video call to the people')


class whatappt1:
    def groups(self):
        print('create a groups for your friends and collegues')

class whatappt2:
    def commuities(self):
        print('you can create communities')

class whatappt3(whatappt1, whatappt2, whatappsv3):
    def status(self):
        print('you can upload status for 24 hrs')

print('----------------------user1----------------------')
user1 = whatappsv1()

user1.message()

print('----------------------user2----------------------')
user2 = whatappsv2()
user2.message()
user2.audiocall()


print('----------------------user3----------------------')
user3 = whatappsv3()
user3.message()
user3.audiocall()
user3.videocall()

print('----------------------app1----------------------')
app1 = whatappt1()
app1.groups()

print('----------------------app1----------------------')
app1 = whatappt1()
app1.groups()


print('----------------------app2----------------------')
app2 = whatappt2()
app2.commuities()


print('----------------------app3----------------------')
app3 = whatappt3()
app3.status()
app3.groups()
app3.commuities()
app3.videocall()


'''
----------------------user1----------------------
you can send a message
----------------------user2----------------------
you can send a message
you can call to the people
----------------------user3----------------------
you can send a message
you can call to the people
you can video call to the people
----------------------app1----------------------
create a groups for your friends and collegues
----------------------app1----------------------
create a groups for your friends and collegues
----------------------app2----------------------
you can create communities
----------------------app3----------------------
you can upload status for 24 hrs
create a groups for your friends and collegues
you can create communities
you can video call to the people
'''
