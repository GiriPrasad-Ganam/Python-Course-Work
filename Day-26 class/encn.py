# class ProfileStatus:

#     def _init(self):
#         self.__foryou = ''
#         self._forconnection = ''
#         self.foreveryone = ''

#     #public: direct access outside    #  


#     #private:
#     def geturl(self):       # display data
#         return self.__foryou  

    
#     def seturl(self,url):   # set the value / data
#         self.__foryou= url



#     #protected

#     @property
#     def giveaccess(self):
#         return self._forconnection

#     @giveaccess.setter
#     def giveaccess(self, url):
#         self._forconnection = url



# user = ProfileStatus()

# #public
# print(f'before update: {user.foreveryone}')
# user.foreveryone = 'Python.png'             #direct update public variable
# print(f'after update: {user.foreveryone}')

# #private

# print(f'before update: {user.geturl()}')
# user.seturl('function.py')             #we not direct update. we create a another function. In that function we can access private variable
# print(f'after update: {user.geturl}')


# #protected

# print(f'before update: {user.giveaccess}')
# user.giveaccess = "java.png"             #use property, defined the '@property' this property method can acess the protected variable
# print(f'after update: {user.giveaccess}')




class Instagram:
    def __init__(self, username, password):
        self.username = username
        self.__password = password        
        self._post = []


    def get_password(self):
        return self.__password

    def set_password(self, newpassword):
        self.__password = newpassword

    @property
    def accesspost(self):
        return self._post

    @accesspost.setter
    def accesspost(self, newpost):
        self._post.append(newpost)
        

user = Instagram('vijay','v@345')


print(f'before update: {user.username}')
user.username = 'shiva'             #direct update public variable
print(f'after update: {user.username}')

'''
before update: vijay
after update: shiva
'''

print(f'before update: {user.get_password()}')
user.set_password('master@123')             #we not direct update. we create a another function. In that function we can access private variable
print(f'after update: {user.get_password()}')




print(f'before update: {user.accesspost}')
user.accesspost = 'sun'    
user.accesspost = 'sunset' 
user.accesspost = 'sunrise' 
         #use property, defined the '@property' this property method can acess the protected variable
print(f'after update: {user.accesspost}')



'''
before update: vijay
after update: shiva
before update: v@345
after update: master@123
before update: []
after update: ['sun', 'sunset', 'sunrise']
'''    