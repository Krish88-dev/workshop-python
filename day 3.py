# i=list(map(int,input().split()))
# print("max : ",max(i),end=" ")
# print("min : ", min(i))
##OR
# arr=list(map(int,input().split()))
# max=min=arr[0]
# for i in range(len(arr)):
#     if arr[i]>max:
#         max+=arr[i]
#     elif arr[i]<min:
#         min+=arr[i]
# print("max : ",max,end=" ")
# print("min : ", min)

##second largest element in the array

# def sec(num:list):
#     num.sort()
#     print(num[-2])
# arr=list(map(int,input().split()))
# sec(arr)

## remove duplicate

# arr=list(map(int,input().split()))
# dup=[]
# for i in arr:
#     if i not in dup:
#         dup.append(i)
    
# print(dup)

# ##count negative and positive
# def count(num:list):
#     pos=0
#     neg=0
#     for i in (num):
#         if i<0:
#             neg+=1
#         else:
#             pos+=1
#     return neg,pos
# arr=list(map(int,input().split()))
# print(count(arr))

##pattern loop
# for i in range(1,4): #rows
#     for j in range(1,4):#coloum   111 222 333
#         print(i,end=" ")
#     print()

# n=int(input("enter the num of rows"))
# for i in range(1,n+1): #rows
#     for j in range(1,n+1):#col  same as the above for n row
#         print(i,end=" ")
#     print()


# n=int(input("enter the num of rows "))
# for i in range(1,n+1): #rows
#     for j in range(1,n+1):#col  capital ABCD
#         print(chr(64+i),end=" ")
#     print()


# n=int(input("enter the num of rows"))
# for i in range(1,n+1): #rows
#     for j in range(1,n+1):#col  small abcd
#         print(chr(96+i),end=" ")
#     print()

# n=int(input("enter the num of rows "))
# for i in range(1,n+1): #rows    reverse number
#     for j in range(1,n+1):#col
#         print(n+1-i,end=" ")
#     print()

# n=int(input("enter the num of rows "))
# for i in range(1,n+1): #rows
#     for j in range(1,n+1):#col   star program
#         print("*",end=" ")
#     print()

# n=int(input("enter the num of rows "))
# for i in range(1,n+1): #rows 1 22 333 4444 ...
#     for j in range(1,i+1):#col
#         print(i,end=" ")
#     print()

# n=int(input("enter the num of rows "))
# for i in range(1,n+1): #rows
#     for j in range(1,n+2-i):#col  EEEEE  DDDD ...A
#         print(chr(65+n-i),end=" ") 
#     print()


# n=int(input("enter the num of rows "))
# for i in range(1,n+1): #rows
#     print(" "*(n-i),end=" ")  #pyramid
#     for j in range(1,i+1):#col
#         print(i,end=" ")
#     print()

'''
##base class : A class which inherits its property to another is called base class or parent class
##derived class: A class in which properties are inherited called as derived class or child clas
  class A
    |
  class B
  '''

##single level inheritance
# class college: #parent class
#     def collect_name(self): #member function of college
#         print("modern")
# class student(college): #child class
#     def student_info(self):#member function
#         print("name : krish")
#         print("branch : IT")
# obj=student()  #object create child class
# obj.collect_name()
# obj.student_info()

# def dup(num:list):
#     list={}
#     result=[]
#     for i in num:
#         if i in list:
#             list[i]+=1
#         else:
#             list[i]=1
#     for i in list:
#         if list[i]>1:
#             result.append(i)
#     return result
# print(dup([1,2,3,4,4]))
  
##multi level inheritance
# class clg:
#     def clg_name(self):
#         print("modern")
# class student(clg):
#     def stud_info(self):
#         print("name : krish")
#         print("branch : IT")
# class exam(student):
#     def subject(self):
#         print("subj1 : math")
#         print("subj2 : java")
# obj=exam()
# obj.clg_name()
# obj.stud_info()
# obj.subject()

##multiple inheritance

# class submarks: #parent class 1
#     math =int(input("enter the marks of math : "))
#     DE=int(input("enter the marks of DE : "))
#     c=int(input("enter the marks of C : "))
# class practical: #parent class 2
#     cpractical=int(input("enter the marks of practical : "))
# class result(submarks,practical):# child class
#      #print("if student pass in both theory and practical then pass else fail")
#     def total(self):
#         if self.math>=40 and self.DE>=40 and self.c>=40 and self.cpractical>=20:
#             print("pass")
#         else:
#             print("fail")
# obj=result()
# obj.total()

# class A:
#     def add(self):
#         print("a")
# class B:
#     def sub(self):
#         print("b")
# class c(A ,B):
#     def total(self):
#         print("both")
# obj=c()
# obj.add()
# obj.sub()

# n=int(input())
# list=list(map(int,input().split()))
# total=0
# for i in range(n-1):
#     total+=abs(list[i]-list[i+1])
    
# print(total)

# import datetime
# date=datetime.datetime.now()
# print(date)
# print("it now:{:%d/%m/%y %H:%M:%S}".format(date))

# val=[1,2,3,4,5,5,1,2,4,4,6,6,6]
# print(val.index(1))
# print(val.index(2))
# print(val.index(3))
# print(val.index(4))
# print(val.index(5))
# print(val.index(6))

##list comprehension
# s=[i*i for i in range(1,11)]
# print(s)

# val=[2**i for i in range(1,6)]
# print(val)  

# val=[i for i in s if i%2==0]
# print(val)

##dictionary comprehension
# dict={i:i*i for i in range(1,6)}
# print(dict)

# sq={i:2*i for i in range(1,6)}
# print(sq)

# a,b=map(int,input().split())
# print("product=",a*b)
##OR
# a,b={int(i) for i in input().split()}
# print("product=",a*b)
# a,b=map(float,input().split())
# print("product=",a*b)
  
##replace a string with another string
# s=" "
# s1=s.replace(" ","_")
# print(s1)

##all occurrences will be replaced
# s="abababab"
# s1=s.replace("a","b")
# print(s1)