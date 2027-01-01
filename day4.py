'''#polymorphism
-polymorphism means having many forms
-we can define polymorphism as the ability of a message to be displayed in more than one form 
-eq:A person in real world can perform many task at a time like at the same time can watch tv,eat food 

2 types of polymorphsim
1-- compile time polymorphism   function overloading
2-- run time polymorphism        function overriding


method overloading
A method having same name but different argument then such type of method is called method overloading.
In python method overloading is not possible.
If we are trying to declare mulltiple methods with same name and different numbers of argument then python will 
always consider onnly last methods'''

# class arith:
#     def add(self,a):
#         print(a)
#     def add(sef,a,b):
#         print(a+b)
#     def add(self,a,b,c):
#         print(a+b+c)
# obj=arith()
# obj.add(2)
# obj.add(2,3)
# obj.add(2,3,4)

# #contructor overloading error ,consider last constructor
# class arith:
#      def __init__(self):
#          print("there is no argument")
#      def __init__(self,a):
#          print(a)
#      def __init__(sef,a,b):
#          print(a+b)
# obj=arith()
# obj=arith(10)
# obj=arith(10,20)

'''operator overloading:-
here operator is same operator for multiple purpose is known as operator overloading it is supported by python
eq= + operator can do both addition and string concatenation in case of string data'''
# class deposit:
#     def __init__(self,cash):
#         self.cash =cash
# d1=deposit(1000)
# d2=deposit(2000)
# print(d1+d2)
'''magic method available for every operator to overload any operator 
we have to overwrite that method in our class .the __add__ method is a  magic method which get called when 
we add two number '''
# class deposit:
#     def __init__(self,cash):
#         self.cash =cash
#     def __add__(self, other):
#         return self.cash +other.cash
# d1=deposit(1000)
# d2=deposit(2000)
# print(d1+d2)

# print('subject marks : ')
# phy=50
# che=57
# math=70
# print("phy = {} che = {} math = {} ".format(phy,che,math))
# print("phy = {0} che = {1} math = {2} ".format(phy,che,math))
# print("phy = {x} che = {y} math = {z} ".format(x=phy,y=che,z=math))
# total=phy+che+math
# print("total marks",f"{total}")
# print("roll nu=","7".zfill(4))

# a = int(input())
# b = int(input())
# arr = list(map(int, input().split()))

# count = 0

# for i in range(a):
#     for j in range(i+1, a):
#         if abs(arr[j] - arr[i] )== b:
#             count += 1

# print(count)

''' method overriding 
method overriding co relating with inheritance because here parent and child relationship comes under the
consideration . in case of inheritance parent class property by default available for child class also 
that means child can also use parent property 
 
so suppose child  is not happy with parent class property the child can redefine its own property as per the 
requirement , this is called method overriding

overriding supports both method and constructor overriding.'''

# class rbi:
#     def homeloan_rbi(self):
#         print("home loan ROT = 7.5 %")
#     def carloan_rbi(self):
#         print("car loan ROT = 8 %")
# class sbi(rbi):
#     def homeloan_rbi(self):
#             print("home loan ROT = 6.5 %")
# obj=sbi()
# obj.homeloan_rbi()
# obj.carloan_rbi()        

# #if we have to access parent class method in child class we have to use super method
# class rbi:
#     def homeloan_rbi(self):
#         print("home loan ROT = 7.5 %")
#     def carloan_rbi(self):
#         print("car loan ROT = 8 %")
# class sbi(rbi):
#     def homeloan_rbi(self):
#             print("home loan ROT = 6.5 %")
#             super().homeloan_rbi()
# obj=sbi()
# obj.homeloan_rbi()
# obj.carloan_rbi()        

# # constructor overriding
# class father:
#     def __init__(self):
#         print("father")
# class child(father):
#     def __init__(self):
#         print("child")
#         #super().__init__()
# obj=child()


# for i in range(1,6): 
#     if i==3:
#         continue
#     print(i,6-i)
# print()

# #zip function can take any multi range function
# for i,j in zip(range(1,6),range(5,0,-1)): 
#     if i==3:
#         continue
#     print(i,"",j)
'''
An abstract class can be considered as a blueprint for other classes.
It allows you to create a set of methods that must be created within
any child classes built from the abstract class.
A class which contains one or more abstract methods is called an abstract class. 
An abstract method is a method that has a declaration but does not have an 
implementation. 

While we are designing large functional units we use an abstract class. 
When we want to provide a common interface for different implementations of a component, 
we use an abstract class.  '''

'''
Why use Abstract Base Classes :
By defining an abstract base class, 
you can define a common Application Program Interface(API) for a set of subclasses.
This capability is especially useful in situations where a third-party is going to provide implementations, 
such as with plugins, but can also help you when working in a large 
team or with a large code-base where keeping all classes in your mind
is difficult or not possible.'''

'''
    How Abstract Base classes work :
    By default, Python does not provide abstract classes. 
    Python comes with a module which provides the base for defining Abstract Base classes(ABC) 
    and that module name is abc. 
    ABC works by decorating methods of the base class as abstract and then registering 
    concrete classes as implementations of the abstract base. 
    A method becomes abstract when decorated with the keyword @abstractmethod. 
    For Example –'''

# from abc import ABC, abstractmethod
# class helpforcode(ABC):  #abstract class
#     @abstractmethod #decoder
#     def training(self): #abstract method
#         pass
#     @abstractmethod
#     def placement(self):
#         pass
# class ankit(helpforcode):
#     def training(self):
#         print("c")

#     def placement(self):
#         print("c placement")
# class rohit(helpforcode):
#     def training(self):
#         print("java")

#     def placement(self):
#         print("java placement")
# class rahul(helpforcode):
#     def training(self):
#         print("python")

#     def placement(self):
#         print("python placement")
# class krish(helpforcode):
#     def training(self):
#         print("c++")
#     def placement(self):
#         print("c++ placement")
# obj1=ankit()
# obj2=krish()
# obj2.training()
# obj2.placement()

# s="Leanring Python Is"
# n=len(s)
# i=0
# print("forward dir")
# while i<n:
#     print(s[i],end=" ")
#     i+=1
# print()
# print("backward dir")
# i=-1
# while i>=-n:
#     print(s[i],end=" ")
#     i-=1


''' wap to accept student name and marks from the keyboard and create a dictectory.also
 display student marks by taking student name as input?'''
# n=int(input("enter the number of student :"))
# d={}
# for i in range(n):
#     name=input("enter student name: ")
#     marks=input("enter student marks: ")
#     d[name]=marks
# while True:
#     name=input("enter student name to get marks : ")
#     marks=d.get(name,-1)
#     if marks==-1:
#         print("student not found")
#     else:
#         print("the marks of",name,"are",marks)
#     option=input("do you want to find another student marks Yes|No ")
#     if option=="No":
#         break
# print("thank you")

# s=input("enter string")
# i=0
# print("chr at even postion : ")
# while i<len(s):
#     print(s[i],end=",")
#     i+=2
# print()
# print("char at odd position: ")
# i=1
# while i<len(s):
#     print(s[i],end=",")
#     i+=2


# a=[[100,198,333,323],
#    [122,232,221,111],
#    [223,565,245,764]]
# b=[]
# for i in range(3):
#     j=0
#     max=a[i][j]
#     for j in range(4):
#         c_max=a[i][j]
#         if max<c_max:
#             max=c_max
#     b.append(max)
                
# print(*b)

'''
Encapsulation

Encapsulation is a process of protecting the data and functionality of a class in a single unit.
This mechanism is often used to protect the data of an object from other objects.
It's one of the fundamental principles in any programing language that supports object-oriented programming.
we can protect the variables in the class by marking them as private. we need to add 
two underscores as a prefix to make a variable private.
Once we make a variable as private, we can't access then directly from the cojects of that class.
Now, let's see how to create private variables : 
__ double underscore => private
_single underscore => protect
'''
import sys 
def add():
    a=int(input("enter first number : "))
    b=int(input("enter second number : "))
    print("the sum is : ",a+b)
    print()

def subtract():
    a=int(input("enter first number : "))
    b=int(input("enter second number : "))
    print("the difference is : ",a-b)
    print()

def multiply():
    a=int(input("enter first number : "))
    b=int(input("enter second number : "))
    print("the product is : ",a*b) 
    print()

def divide():
    a=int(input("enter first number : "))
    b=int(input("enter second number : "))
    print("the quotient is : ",a/b)
    print()

while True:
    print("1,addition")
    print("2,subtraction")
    print("3,multiplication")
    print("4,division")
    print("5,exit")
    choice=int(input("enter your choice : "))
    if choice==5:
        sys.exit()
    if choice==1:
        add()
    elif choice==2:
        subtract()
    elif choice==3:
        multiply()
    elif choice==4:
        divide()
    