#exception handling: manage an error and continue program safetly
#--------------------------

'''
single exception handling program:
--------------------------------------
'''

# try:                #write block of code which get runtime error or logical error inside try block
#     z = 'a' + 1
# except TypeError:   #handle try block of code and define the what type of error 
#     print("we can't add diff datatypes")
# else:               #there is any no error. return else block
#     print("No Error:", z)
# finally:            #no exception or exception whatever it return finally block.
#     print('End of the Program')


# '''
# we can't add diff datatypes
# End of the Program

# '''

# '''
# multiple exception handling program:
# --------------------------------------
# '''



# try:  
#                   #write block of code which get runtime error or logical error inside try block
#     a = a+10    #name error
#     l = [2,3,4,12,21]
#     print(l[10])    #index out of range
#     a = 10/0        #zero not divisible
#     k = {1:1,2:2,3:3}
#     print(k[4])     #keyerror
#     c = int(input('Enter the num: '))   #value error
#     z = 'a' + 1     #type error
# except TypeError:   #handle try block of code and define the what type of error 
#     print("we can't add diff datatypes")
# except NameError:
#     print("we can't add diff datatype")
# except KeyError:
#     print('The key is not present')
# except ZeroDivisionError:
#     print("we can't divide with zero")
# except IndexError:
#     print('index is not present')
# except ValueError:
#     print('give proper data types')
# else:               #there is any no error. return else block
#     print("No Error:", z)
# finally:            #no exception or exception whatever it return finally block.
#     print('End of the Program')


'''
we can't add diff datatypes
End of the Program
we can't add diff datatype
End of the Program
'''

'''
                        ||
                        ||
                        \/
======================simplify================================
'''


# try:  
#                   #write block of code which get runtime error or logical error inside try block
#     a = a+10    #name error
#     l = [2,3,4,12,21]
#     print(l[10])    #index out of range
#     a = 10/0        #zero not divisible
#     k = {1:1,2:2,3:3}
#     print(k[4])     
#     c = int(input('Enter the num: '))   
#     z = 'a' + 1     
# except (TypeError,NameError,KeyError, ZeroDivisionError, IndexError, ValueError) as e:    
#     print('Error occurs :', e)
# else:
#     print("No Error:", z)
# finally:            
#     print('End of the Program')


'''
Error occurs : name 'a' is not defined
End of the Program
'''

'''
=====================||===========================
            easily way defined
=====================||==========================
'''



# try:  
#                   #write block of code which get runtime error or logical error inside try block
#     a = a+10    #name error
#     l = [2,3,4,12,21]
#     print(l[10])    #index out of range
#     a = 10/0        #zero not divisible
#     k = {1:1,2:2,3:3}
#     print(k[4])     
#     c = int(input('Enter the num: '))   
#     z = 'a' + 1     
# except Exception as e:    
#     print('Error occurs :', e)
# else:
#     print("No Error:", z)
# finally:            
#     print('End of the Program')


'''
Error occurs : name 'a' is not defined
End of the Program
'''


'''
++++++++++++++++++++++++++++++++++++++++++++
raise:
+++++++++++++++++++++++++++++++++++++++++++++
'''

try:  
    a = int(input("Enter the amount: "))
    if a<0:
        raise Exception("Enter the proper amount") 
   
except Exception as e:    
    print('Error occurs :', e)
else:
    print("No Error:", a)
finally:            
    print('End of the Program')

'''
Enter the amount: 200
No Error: 200
End of the Program

Enter the amount: 0
No Error: 0
End of the Program

Enter the amount: -12
Error occurs : Enter the proper amount
End of the Program

'''
