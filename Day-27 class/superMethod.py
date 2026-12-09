#super methods : Is a different class have same method name that use this 'super().method name'

class whatappsv1:
    def status(self):
        print('you can uload the images and video as status for 24hrs')


class whatappsv2(whatappsv1):
    def status(self):
        super().status()
        print('you can react/ reply to the status')

class whatappsv3(whatappsv2):
    def status(self):
        super().status()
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
you can uload the images and video as status for 24hrs
you can react/ reply to the status
-----------------user3-----------
you can uload the images and video as status for 24hrs
you can react/ reply to the status
you can text / comment to the status
'''