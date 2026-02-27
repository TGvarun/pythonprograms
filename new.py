#ex1
#age = int(input("enter your age : "))
#if age >= 18 and age<30:
#    print("you are eligiable for voting")
#elif age >= 30 and age < 50:
 #   print('you are sliver jubile')
#elif age >=50 :
 #   print('''you are eligible for pension''')
#else :
 #   print(" you are below 18 so no vote")
    
#salary = int(input("enter your salary : "))
#create_score = int(input("enter your create score : "))

#if salary >= 50000 and create_score > 700:
#    print("eligible for loan")
#elif salary >= 60000 and create_score < 600 :
#    print("not eligible for loan ")

#    print("no enough salary or create score for loan")    


#ex3


#marks =int(input("enter your marks :"))
#if marks >= 90 :
#    print("A grade")
#elif marks >= 80 and marks <90:
#    print("B grade")
#elif marks >= 70 and marks <80 :
#    print("C grade")
#elif marks >=60 and marks <70 :
#    print("D grade")
#elif marks >=50 and marks <60 :
#    print("E grade")
#else :
#    print("F grade") 

#num = int(input("enter your number : "))
#if num > 0 :
#    if num % 2 == 0 :
#        print(" number is even")
#    else :
#        print("number is odd")
#elif num == 0 :
#        print("number is zero")
#elif num < 0 :
#    print("number is negitive")
    
#EX4
 
#salary =int(input("enter your salary"))
#if salary > 50000 :
#    salary = salary - 25000
#    print("tax deductions",salary)
#else: 
#    print("no tax")

#ex5
#username1 = "samaltman"
#password ="mansalgan2"
#username = input("enter your username : ")
#password1 = input("enter your password : ")
#if username == username1 and password == password1:
#    print("sucessful")
#else:
#    print("wrong username or password")

#name = input("enter name")
#if ch in 'aeiou':
#printf("vowel")
#else:
#    print("consonant")

#bill = int(input("enter the bill amount :"))
#if bill > 10000 :
#    bill =bill - bill*0.2
#    print("after discount",bill)
#elif bill >=5000 and bill < 10000 :
#    bill = bill - bill*0.1
#    print("after discount",bill)
#    print("no discount")

#ep6
# username = "samaltman"
# password = "mansalgan2"
# balance = 10000
# login_username = input("enter your username : ")
# login_password = input("enter your password : ")
# if login_username == username and login_password == password:
#     while True:
#             print("1. deposit")
#             print("2. withdrawl")
#             print("3. view details")
#             choice = int(input("enter your choice : "))
#             if choice == 1:
#                 deposit_amount = int(input("enter the deposit amount : "))
#                 balance += deposit_amount
#                 print("after deposit",balance)
#             elif choice == 2:
#                 withdrawl_amount = int(input("enter the withdrawl amount : "))
#                 if balance >= withdrawl_amount:
#                     balance -= withdrawl_amount
#                     print("after withdrawl",balance)
#                 else:
#                     print("insufficient balance")
#             elif choice == 3:
#                 print("your name :",username)
#                 print("your balance is",balance)
#             else:
#                 break
#     else:
#         print("wrong username or password")
        
        
        
        
        
        
        
        
        
#l =[2,4,6,8,9,12,45,56]
#l.remove(4)
#print(l)
#l.insert(3,60)
#print(l)
#l.pop(2)
#print(l)
#l.append(30)
#print(l)

# A={1,2,3,4,5}
# B={9,8,7,6,10}
# print(A.issubset(B)) 

'''
student = {
    'name' : 'shankar',
    'age' :21,
    'marks' : 98
}
print(student.get('grade'))
print(student['age'])
print(student.keys())
print(student.values())
print(student.items())
student.update({'age' : 23})
student.update({'city' : 'ballari'})
print(student.items())
student.clear()
print(student)

'''

nums = [1,2,3,4,5]

result = { x : 'even' if x%2 == 0 else 'odd' for  x in nums}
print(result)


# ex6


# for i in range(1,11) :
#     print(i**2,end=' ')
    
# l =   

# ex7

