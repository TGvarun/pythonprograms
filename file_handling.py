new = open('bitm.txt','w')
new.write('hello\n')
new.write('byeeeee\n')
new.write('completed\n')
new.close()

n = open('bitm.txt','a')
n.write('you are looking cool\n')

# p =open('bitm.txt','r')
# result = p.readlines()
# print(result)

# for value in result :
#     print(value.strip())
    
# with open('bitm.txt','r') as p :
#     result = p.readlines()
    # for value in result :
    #     print(value.strip())
    
# count lines

# with open('bitm.txt','r') as p :
#     print(len(result))
    
# write lines

# with open("even_numbers.txt",'w') as file :
#     for i in range(1,12) :
#         if i % 2 == 0 :
#             file.write(str(i) + '\n')

with open("bitm.txt",'r') as file:
    lines = file.readlines()
    for line in lines :
        if 'hello' in line :
            print(line.strip())
        # else :
        #     print('no word found')