# import 

# joke = pyjokes.get_joke()
# print(joke)

# s = '"python" is\bprogramming languange'
# print(s)

# import numpy as np

# a = np.array([1,2,3,4])
# b = np.array([5,6,7,8])
# c=a+b
# print(c)

# text = "python"

# print(text.center(20," "))
# print(text.ljust(20,"-"))
# print(text.rjust(20,'*'))

# 1.find , index , count , startswith , endswith

# find the number of vowels

'''
# s = "Python Progr8565454amming12345"
# digit = 0
# constants =0
# for ch in s:
#     if ch in "1234567890" :
#         digit +=1
#         print(ch)
#     else :
#         constants +=1

# print("digit are :",digit)
# print(" constants are : ",constants)    
'''

# print("hello".islower())
# print("HELLO".isupper())
# print('Hello'.istitle())
# print("124".isdigit())
# print("     ".isspace())
# print("variable_name".isidentifier())
# print("print".isprintable())
# print("10".isdecimal())
# print("²".isnumeric())

# l = ['india' , 'usa']
# print('@'.join(l))

# upper = 'hello how are you'
# print(upper.upper())

# lower = 'HELLO'
# print(lower.lower())

# s = 'hellobabajipython'
# print(s.count('a'))
# for ch in s:
#     temp = chr(ord(ch) - 32)
#     print(temp,end=' ')
# print(s.startswith('hello'))
# print(s.endswith('.com'))
# print(s.replace(" ","_"))
# print(s.index("python"))
# print(s.isdigit())
# print(s.isalpha())
# num = '   hello how are  you  '
# print(num.lstrip())
# print(num.rstrip())
# print(num.strip())
# num = 'hrllov utf'
# print(num.capitalize())
# print(num.split())
# p = ['hello','how','dare']
# print(','.join(p))
 
# create a validation password which is having len more than 8 character and it shouls contain 1 lower 1 upper and number and special characters
'''
password = input("enter your password :")
has_upper = False
has_lower = False
has_digit = False
has_special = False

def passwordchecker():
    temp = '!@#$%^&*()_+|}{":?><,./;'
    for i in password :
        if len(password) >= 8 :
            if password.islower():
                return has_upper ==True 
            elif password.isupper() :
               return  has_upper == True
            elif password.isdigit() :
                return has_digit == False
            elif password == temp :
               return  has_special == True
            
        if not has_upper:
            print("it should contain atleast one upper")
        if not has_lower:
            print("it should contain one lower atleast")
        if not has_digit :
            print("it should contain atleast one number")
        if not has_special:
            print("it should contain atleast one special")
if has_upper == True and has_lower == True and has_digit == True and has_special == True :
    print("valid")
'''
username = input("enter your username")
password = input("enter your password")

# def login() :
#     if username  =='raksha' and password == 'sanjeev':
#         print("login sucessful")
