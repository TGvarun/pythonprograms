# try :
#     age = int(input("enter your age : "))
#     print(age)
# except ValueError :
#     print('enter numerical value')
  
'''
# ZeroDivisionError  
try : 
    num1 =  int(input('enter a number : '))
    num2 = int(input("enter a number : "))
    result = num1/num2
    print(result)
except ValueError:
    print("enter valid number")
except ZeroDivisionError :
    print(' number cant divisible bt zero')
else :
    new = result + 12000
    print(new)
finally :
    print("execution is completed")
    
'''

#example
'''
try :
    file = open("sampletext.txt","r")
    content = file.read()
    
'''

# try : 
#     num = int(input("enter the number : "))
#     result = 100/num
# except Exception :
#     print("something")

#INDEXERROR
# lst = [10,20,30]
# index = int(input("enter the index"))
# print(lst[index])

# Keyerror
# data = {"name" : 'Anwar' , "age" : 22}
# key = input("enter key : ")
# print(data[key])

# TYPE ERROR
# a = 10
# b = " 5 "
# print(a + b)

AttributeError
x = 100
x.append(10)

#ZeroDivisionError inside funtion

# def division(a,b) :
#     try :
#         result = a/b
#     except ZeroDivisionError :
#         print(" not divisible by zero")
        
# a = int(input("enter the number a : "))
# b = int(input("enter the number b : "))
# division(a,b)
        