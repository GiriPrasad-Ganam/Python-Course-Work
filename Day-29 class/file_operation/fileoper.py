# file = open('sample.txt','r')

# print(file.read())  # read entire file
# file.seek(0)

# '''
# hello, I am coder
# today topics:
# exception handle
# except 
# else
# finally 
# try

# '''


# print(file.readline())  # read one line
# file.seek(0)

# '''
# hello, I am coder    // zero line
# '''

# print(file.readlines()) # read only line in list type.

# '''
# ['hello, I am coder\n', 'today topics:\n', 'exception handle\n', 'except \n', 'else\n', 'finally \n', 'try']
# '''

# file.close()



'''
recommandation: 
'''
'''
==================
read file: 
==================
'''

# with open('sample.txt','r') as file:

#     print(file.read())  
#     file.seek(0)


#     print(file.readline())  
#     file.seek(0)

#     print(file.readlines())


'''
hello, I am coder
today topics:
exception handle
except 
else
finally 
try


hello, I am coder

['hello, I am coder\n', 'today topics:\n', 'exception handle\n', 'except \n', 'else\n', 'finally \n', 'try']

'''


'''
==================
append file: 
==================
'''


# with open("sample.txt", "a") as file:  # a - append
#     file.write("PS-70")    # add this mentioned file


'''
==================
write file: 
==================
'''


# with open("sample.txt", "w") as file: # w - write
#     file.write("PS-70")         # change text into this write text



'''
===========================
Three Operation: read+, write+, append+
===================================
'''
# with open("sample.txt",'a+') as file: # both things working together
#     file.write("Hello master Dick..") # append
#     file.seek(0)

#     print(file.read())      # read 

'''
PS-70Hello master Dick..
'''
