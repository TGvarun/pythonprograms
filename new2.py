# 
#count = 0
#for i in range(5):
#    num = int(input('enter a num: '))
#    if num > 0:
#        count += 1
    # else:
    #     print('invalid number')
    #     break

#print(count)

        
#ex2

#n = int(input("enter the n numbers"))
#a = 0
#b = 1
#next = b  
#count = 1

#while count <= n:
#    print(next, end=" ")
#    count += 1
#    a, b = b, next
#    next = a + b
#print()
 
 #palindrome
 
#ch = int(input("enter the 3 digit number : "))
#rig = ch
#rev= 0
#for i in range(3) :
#    rev = ch%10 + rev*10
#    ch = int(ch/10)

#if rig == rev :
#    print(" pailndrome")
#else :
#    print ("not")

#num = int(input("Enter a number: "))

#sum = 0

#temp = num
#while temp > 0:
#   digit = temp % 10
#   sum += digit ** 3
#   temp //= 10

#if num == sum:
#   print(num,"is an Armstrong number")
#else:
#   print(num,"is not an Armstrong number")

#min and max number

l = [10,15,70,40,50]
min = l[0]
for i in l :
    if min < i :
        min =i
print("min is ",min)

max =l[0]
for i in l :
    if max > i :
        max =i
print("max is ",max)