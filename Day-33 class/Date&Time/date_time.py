from datetime import date, time, datetime, timedelta


# today = date.today()

# print(today)
# print(today.day)
# print(today.month)
# print(today.year)
# print(today.weekday()) #mon-0, tue-1............sun-6

'''
2026-12-04
4
12
2026
4

'''

# year, month, day = tuple(map(int, input('Enter the date:').split('-')))

# print(date(year,month,day)) # check user give date is correct or not(validation).

'''
Enter the date:2031-02-28
2031-02-28

print(date(year,month,day)) # check user give date is correct or not.
          ~~~~^^^^^^^^^^^^^^^^
ValueError: year 20334 is out of range
'''

# Time validation
#

# print(time(12,8,18)) # hours, minutes, seconds

'''
12:08:18
'''

# now = datetime.now() # current time,date

# print(now)
# print(now.day)
# print(now.month)
# print(now.year)
# print(now.weekday())
# print(now.hour)
# print(now.minute)
# print(now.second)


'''
2026-12-04 11:43:52.541094   //now Date, time
4
12
2026
4
11
43
52
'''

# strftime -format of print:

# now = datetime.now()


# print(now.strftime('%d %m %y')) 
# print(now.strftime('%D %M %Y'))
# print(now.strftime('%d %b %Y'))

# '''
# 04 12 26
# 12/04/26 53 2026
# 04 Dec 2026
# '''


# print(now.strftime('%H %M %S %d %m %y')) 
# '''
# 11 53 32 04 12 26
# '''

# print(now.strftime(' %d %m %y %H %M %S %p'))

# '''
#  04 12 26 11 53 32 AM
# '''
# print(now.strftime(' %d %m %y %I %M %S %p'))
# '''
# 04 12 26 11 53 32 AM
# '''

# print(now.strftime('%a, %d %m %y, %I %M %S , %p'))
# print(now.strftime('%A, %d %m %y, %I %M %S , %p'))
# print(now.strftime('%A, %d %b %Y, %I %M %S , %p'))
# print(now.strftime('%A, %d %B %Y, %I %M %S , %p'))

'''
Fri, 04 12 26, 11 53 32 , AM
Friday, 04 12 26, 11 53 32 , AM
Friday, 04 Dec 2026, 11 53 32 , AM
Friday, 04 December 2026, 11 53 32 , AM
'''


# timedelta -- future time to current now or today time, date


# today = date.today()

# now = datetime.now()

# d15 = now + timedelta(minutes=15)
# h3 = now + timedelta(hours=3)
# d7 = today + timedelta(days=7)

# print(d15)
# print(h3)
# print(d7)


'''
2026-12-04 12:16:02.702659
2026-12-04 15:01:02.702659
2026-12-11
'''











































