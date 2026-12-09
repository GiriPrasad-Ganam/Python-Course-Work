#check name is valid or invalid:
import re 

# name = input('Enter your name: ')

# pattern =r'^[a-zA-Z]{2,15}( [a-zA-Z]{2,15})+$'

# res = re.fullmatch(pattern, name)

# print('valid' if res else 'invalid')

'''
Enter your name: giri prasad gganam
valid
'''


#check username is valid or invalid:

# username = input('Enter your username: ')

# pattern =r'^[a-z0-9\._]{1,}$'

# res = re.fullmatch(pattern, username)

# print('valid' if res else 'invalid')

'''
Enter your username: shadow mann.mankjd
invalid

Enter your username: shadow.man1234_master
valid
'''

#check emailid is valid or invalid:


# EmailId = input('Enter your EmailID: ') #giriprasad@gmail.com

# pattern =r'^[a-zA-Z0-9\._]+@[a-zA-Z0-9\._]+\.[a-z]{2,}$'

# res = re.fullmatch(pattern, EmailId)

# print('valid' if res else 'invalid')

'''
Enter your EmailID: giriprasadganam@gmail.com
valid

Enter your EmailID: master.@gmail.com
valid

Enter your EmailID: master.gmail@com
invalid
'''

#check phonenumber is valid or invalid:

# PhoneNumber = input('Enter your PhoneNumber: ') #+91 9154568269

# pattern =r'^(?:\+91|0) [6-9]\d{9}$'    

# res = re.fullmatch(pattern, PhoneNumber)

# print('valid' if res else 'invalid')

'''
Enter your PhoneNumber: +91 9154568269
valid
'''

#check Password is valid or invalid:

# Password = input('Enter your Password: ') 

# pattern =r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@!#\$_\.\+\*])[a-zA-Z0-9\.\+\*_#@!]{8,}$'     #?= atleast one allowed

# res = re.fullmatch(pattern, Password)

# print('valid' if res else 'invalid')


'''
Enter your Password: 1234667@jk
invalid

Enter your Password: Giri@prasad_369
valid
'''


#-------------------------------------------------------------------------------
#   (?=...) – Positive Lookahead
#   Checks whether a particular pattern exists after the current position,
#   without including that pattern in the match.
#-------------------------------------------------------------------------------


# Example: Find numbers followed by ₹.
# import re
# text = "100₹ 200$ 300₹"
# result = re.findall(r"\d+(?=₹)", text)
# print(result)



# Output:
# ['100', '300']



# How does it work?
# - \d+ → Matches one or more digits.
# - (?=₹) → Checks whether ₹ comes immediately after the digits.
# - The ₹ symbol is checked but not included in the result.



#-------------------------------------------------------------------------------
#   (?:...) – Non-Capturing Group
#   Groups multiple characters or patterns together without creating a separate capturing group.
#   
#-------------------------------------------------------------------------------

# import re

# text = "cat dog rat"

# result = re.findall(r"(?:cat|dog)", text)

# print(result)



# ['cat', 'dog']



# How does it work?
# - (?:...) → Creates a group without capturing it separately.
# - cat|dog → Matches either cat OR dog.
# - | means OR.
# Difference between () and (?:)




#-------------------------------------------------------------------------------
#   .* – Any Character, Zero or More Times
#   . → Matches almost any character except a newline by default.
# * → Matches zero or more repetitions.
#   
#-------------------------------------------------------------------------------

# import re

# text = "Python is very easy"

# result = re.findall(r"Python.*", text)

# print(result)

# ['Python is very easy']
















