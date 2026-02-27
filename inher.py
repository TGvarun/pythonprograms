# class Emp :
#     def __init__(self,name):
#         self.name = name
# class details(Emp):
#     def __init__(self,age,salary,name):
#         super().__init__(name)
#         self.age = age
#         self.salary = salary
        
# class add_details(details):
#     def __init__(self, id,salary,age):
#         super().__init__(salary,age)
#         self.id = id

# d = details(20 , 3000000 , 'vaya')
# print(d.age)
# print(d.salary)
 
"""
class person :
     def __init__(self,name,age):
        self.name = name
        self.age = age
        
class student(person):
    def __init__(self,course, name, age):
        super().__init__(name, age)
        self.course = course
        
d = student("physics","aradya",20)
print(d.course)
print(d.name)
print(d.age)
 
"""

# class A :
#     def fun1(self) :
#         print("belongs to class 1")
        
# class B :
#     def fun2(self) :
#         print("belongs to class 2")
        
# class C(A):
#     def func3(self):
#         print("belongs to class 3")
        
# c =C()
# c.fun1()
               
'''
class grandparent:
    def house(self,add,bhk):
        print("grandparent")
        self.add = add
        self.bhk = bhk
        
        
class parent(grandparent):
    def car(self,wheels,add,bhk):
        super.__init__(add,bhk)
        self.wheels = wheels
        
class child(parent) : 
    def seat(self,persons,wheels,add,bhk):
        super.__init__(wheels,add,bhk)
        self.persons = persons
        print("child")
        
df = child()
print(df.persons)
print(df.wheels)
print(df.bhk)

'''
