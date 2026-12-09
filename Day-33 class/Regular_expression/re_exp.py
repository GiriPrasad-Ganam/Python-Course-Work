# regular expression:

#match function
#Checks for a match only at the beginning of the string.


import re


# pattern = r'[0-9]'

# text = '7codegnan'

# res = re.match(pattern, text)   # check begin of chars in the string.

# print("pattern is found"if res else "pattern is Not found")

# '''
# pattern is found
# '''

# print(res.group() if res else "pattern is Not found") #returns the entire match.

'''
7
'''

# search -- entire string look.

#it is give single search in string only char get
# pattern = r'[0-9]'
# text = 'code892gnan'

# res = re.search(pattern, text) 

# print(res.group() if res else "not found")



# return full search char in the string.
# pattern = r'[0-9]+'
# text = 'code892gnan'

# res = re.search(pattern, text) 

# print(res.group() if res else "not found")



#-------------------------------------------------------
# full match:
# #-------------------------------------------------------

# pattern = r'[0-9]{10}' # define length
# text = '9154568269'
#                                     # define exact length
# res = re.fullmatch(pattern, text) # from begin to end full match all char

# print(res.group() if res else "not found")

'''
9154568269
'''


#-------------------------------------------------------
# find all:
# #-------------------------------------------------------

# pattern = r'[0-9]{2}' 
# text = 'mysql 34 python @ hj456023'
                                    
# res = re.findall(pattern, text) 

# # print(res.group() if res else "not found") # group is not working

# print(res)

'''
['34', '45', '60', '23']        //[0-9]{2}-length
'''


#-------------------------------------------------------
# find iter:
# #-------------------------------------------------------


# pattern = r'[0-9]{2}' 
# text = 'mysql 34 python @ hj456023'                                   
# res = re.finditer(pattern, text)   # iteration

# for i in res:
#     print(i.group(), i.start())

'''
34 6        // -i.group(value), i.start(index)
45 20
60 22
23 24

'''

#-------------------------------------------------------
# split:
# #-------------------------------------------------------



# pattern = r'[0-9]' 
# text = 'mysql 34 pyth12on @ hj456023'   # split is divided the string depend on character                                
# res = re.split(pattern, text) 


# print(res)

'''
['mysql ', '', ' pyth', '', 'on @ hj', '', '', '', '', '', '']
'''


#-------------------------------------------------------
# sub(replace):
# #-------------------------------------------------------


# pattern = r'[0-9]' 
# text = 'mysql 34 pyth12on @ hj456023'                                  
# res = re.sub(pattern,'*',text) # pattern place replaced some character in the text

# print(res)

'''
mysql ** pyth**on @ hj******
'''


'''
###############################################
meta character
###############################################
'''

# dot character:
'''
.-->Any character except newline (normally)	a.c(dot after any specific mentioned char)
'''

# pattern = r'h.t'    # from begin char h, middle any character, end of 't' character.
# text = 'hip hop hit hot http'                                  
# res = re.findall(pattern,text) 

# print(res)

'''
['hit', 'hot', 'htt']
'''

#----------------------------------------------------------
#^ , $
'''
^	Beginning of string	^Hello
$	End of string	end$
'''
#----------------
#^ 'Begin'
#---------------
# pattern = r'^[hip]'     # start with hip 
# text = 'hip hop hit hot http'                                  
# res = re.findall(pattern,text) 

# print(res)

'''
['h']
'''

#----------------
#$ 'End'
#---------------
# pattern = r'[hit]$'     # end with hit 
# text = 'hip hop hit hot http'                                  
# res = re.findall(pattern,text) 

# print(res)

'''
[]
'''
pattern = r'[hip]$'     # end with hit 
text = 'hip hop hit hot http'                                  
res = re.findall(pattern,text) 

print(res)
'''
['p']
'''

#--------------------------------------
'''
*	Zero or more repetitions	ab*
+	One or more repetitions	ab+
'''
#---------------------------------------

# pattern = r'ab*'     # start a or ab  mean zero or more
# text = 'ab abc abbb abbbbbbb kd abcd'                                  
# res = re.findall(pattern,text) 

# print(res)

'''
['ab', 'ab', 'abbb', 'abbbbbbb', 'ab']
'''
#---------------
#'+'

# pattern = r'ab+'     # start a and b both like ab  mean one or more
# text = 'ab a abc abbb abbbbbbb kd abcd'                                  
# res = re.findall(pattern,text) 

# print(res)

'''
['ab', 'ab', 'abbb', 'abbbbbbb', 'ab']
'''

#---------------------------------------
'''
?	Zero or one repetition	colou?r
'''

# pattern = r'ab?'     
# text = 'ab a aaa abc abbb abbbbbbb kd abcd'                                  
# res = re.findall(pattern,text) 

# print(res)

'''
['ab', 'a', 'a', 'a', 'a', 'ab', 'ab', 'ab', 'ab']
'''



#--------------------------------------------
'''
0 | 1
'''

# pattern = r'0|1'     
# text = '1234 89564646 413440 124650'                                  
# res = re.findall(pattern,text) 

# print(res)

'''
['1', '1', '0', '1', '0']
'''


'''
----------------------------------------------------------------------------
###########################################################################
Day - 34 continue regular expression
###########################################################################
'''

#[abc]	Any one of a, b, or c	[abc] -- check any one of this there in the text.

import re 


# patterns =r'[0-9]'

# text = 'fjkshkfhshf55fsfsg66g'

# res= re.findall(patterns, text)

# print(res)

'''
['5', '5', '6', '6']
'''

#--------------------------------------------------------------------
#check only one thing in the text '(patterns) '.
#
# pattern=r'(abc)'

# text = 'hkshfkhabcbcbead125'

# res =re.findall(pattern, text)

# print(res)

'''
['abc']
'''

#-------------------------------------------------------------
#{n}	Exactly n repetitions	\d{10}


# pattern = r'\d{1,3}'    # give random length or repetitions b/w 1 to 3

# text = 'hks2689hab45cbcbead125'

# res =re.findall(pattern, text)

# print(res)

'''
['268', '9', '45', '125']
'''


#------------------------------------------------------------------------
#\d	--->Any digit (0–9)	\d
#\D	--->Any non-digit	\D
#
#

# pattern = r'\D'

# text = 'hks2689hab45cbcbead125'

# res =re.findall(pattern, text)

# print(res)


'''
['h', 'k', 's', 'h', 'a', 'b', 'c', 'b', 'c', 'b', 'e', 'a', 'd']
'''

#------------------------------------------------------------------------
#Symbol	Meaning	Example
# \w---->Letter, digit or underscore	\w
# \W---->Not a letter, digit or underscore	\W
#


# pattern = r'\w'

# text = 'hks2689hab45cbcbead125'

# res =re.findall(pattern, text)

# print(res)

'''
['h', 'k', 's', '2', '6', '8', '9', 'h', 'a', 'b', 
'4', '5', 'c', 'b', 'c', 'b', 'e', 'a', 'd', '1', '2', '5']
'''

# pattern = r'\W'

# text = 'hks2689ha b45cbc bead125'

# res =re.findall(pattern, text)

# print(res)

'''
[' ', ' ']
'''

#------------------------------------------------------------------------
# \s--->Whitespace	\s
# \S--->Non-whitespace	\S


# pattern = r'\s'

# text = 'hks2689ha b45cbc bead125'

# res =re.findall(pattern, text)

# print(res)

'''
[' ', ' ']
'''

# pattern = r'\S'

# text = 'hks2689ha b45cbc bead125'

# res =re.findall(pattern, text)

# print(res)

'''
['h', 'k', 's', '2', '6', '8', '9', 'h', 'a', 'b', '4',
 '5', 'c', 'b', 'c', 'b', 'e', 'a', 'd', '1', '2', '5']
'''

