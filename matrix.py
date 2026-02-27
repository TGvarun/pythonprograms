#matrix = [[1,2,3],[4,5,6],[7,8,9]]
#total = 0
#for row in matrix :
#    for element in row :
#        total = total + element 
#        print(element, end = ' ')
#print( " total :",total)

#matrix = [[1,2],[3,4]]
#product = 1 
#for row in matrix:
#    for element in row:
#        product = product*element
#print(product)

#evenwords = ["data","science","ai"]

#for word in evenwords :
#    for char in range(0,len(word),2):
            
#        print(word[char],end=' ')

#ex3

#n = int(input("enter the n number : "))
#for i in range(n):
#    print(i)
#sum = 0
#i=1
#while i<= n :
#    sum += i
#    print(sum)
#    i=i+1
    
#ex5
#num = int(input("enter the multiplication number : "))
#i=1
#while i<10:
#    print(f"{num}x{i}={num*i}")
#    i +=1

#ex6
#num = int(input("ENTER THE FACT : "))
 
#fact =1
#i=1
#while i<num : 
#    fact +=fact*i
#    i+=1
#print(fact) 

#functions 

#def celcius_to_faranite(celcuius) :
#    faranite = (celcuius*9/5)+32
#    return faranite

#celcuiu = int(input("enter the inputb:"))
#print(celcius_to_faranite(celcuiu))

#def simple_maths(a,b):   
#    op = input("enter the symbol +,-,*,/,//,% : ")    if op == '+':
#        return a + b
#    elif op == '-':
#        return a - b
#    elif op == '*' :
#        return a * b
#    elif op == '/' :
#        return a / b
#    elif op == '//':
#        return a // b
#    elif op == '%' :
#        return a % b
#    else :
#        print("invalid symbol")
#val1 = int(input("enter the value of a : "))    
#val2 = int(input("enter the value of b : "))
#print("result = ",simple_maths(val1,val2))

#def even_odd (a,b):
#    if a > b :
#        return a 
#    else :
#        return b

#print(even_odd(10,20))  

#def three_digit(num) :
#    if num >=100 and num < 999 or num == 000:
#        print("number is 3 digit :")
#    else :
#        print("not an 3 digit : ")
        
#num = int(input("enter the number : "))
#three_digit(num)      
 
#def is_prime(num):
#    i=1
#    while(i<num):
#        if(i%2==0):
#            print(f"{num} is the prime number")
#            break
#        else :
#            print(f"{num} is not prime number")
#            break
#    i+=1

#num = int(input("enter the number : "))
#is_prime(num)

