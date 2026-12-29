##string
# name="krish"#01234
# print(name[:])
# print(name[1:])
# print(name[:-1])
# print(name[0:4:2])#n-1 4-1
# print(name[:4])
# print(name[-1])
# print(name[::-1])

##wap to remove duplicate characters from a string
# name="krriiish"
# new=""
# for i in name:  
#     if i not in new:
#         new+=i
# print(new)

# #wap to reverse a string
# name="krish"
# n=len(name)
# for i in range(n-1,-1,-1): #time complexity 0(n)
#     print(name[i],end="")

##palindrome
# name="nan"
# if name==name[::-1]: #time complexity O(n)
#     print("palindrome")
# else:           
#     print("not palindrome")

# #count vowels and consonents
# c=0
# v=0
# name="KRISH"
# a='aeiou'
# for i in name.lower():
#     if i in a:
#         v+=1
#     else:
#         c+=1
# print("vowels:",v)
# print("consonents:",c)
        
# v='aeiou'
# w=input()
# found=[]
# for i in w:
#     if i in v:
#         if i not in found:
#             found.append(i)
# print("vowel",found)
# print(len(found),'from the given word=',w)

# s=input()
# count=0
# for i in s:
#     if not i.isalpha():
#        count+=1
# print(count) 



#oops
# class new:
#     x=10
#     def display(self):
#         print("hello")
# obj=new()
# obj.display()
# print(obj.x)

# class new:
#     def __init__(self):
#         print("constructor always execute first")
#     def show(self):
#         print("hello")
# obj=new()
# obj.show()
# ob1=new()

# class hod:
#     def __init__(self,name,mobile_no,email):
#         self.name=name
#         self.mobile_no=mobile_no
#         self.email=email
#     def show(self):
#         print("name:",self.name)
#         print("mobile_no:",self.mobile_no)
#         print("email:",self.email)
# obj=hod('krish','120038482','krish@example.com')
# obj.show()

##instance var create seperate memory for each object ,object dependant
# class new:
#     def __init__(self):
#         self.a=10
# obj1=new()
# obj1.a=20
# obj2=new()
# obj3=new()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)

##static var does not depend on object,but we can call it by object
# class new:
#     s=10
#     def __init__(self):
#         self.name="krish"
# obj1=new()
# obj2=new()
# obj3=new()
# new.s=50
# print(obj1.s)
# print(obj2.s)

# class college:
#     collegename="modern college"  #static var(1 memory)
#     def __init__(self):
#         self.studentname="krish" #instance var(3 memory)
# principal=college()
# teacher=college()
# acc=college()
# print("principal =",principal.collegename,"  ",principal.studentname)
# print("teacher =",teacher.collegename,"  ",teacher.studentname)
# print("acc=",acc.collegename," ",acc.studentname)
# college.collegename="HBD"  #secound way to add static var
# principal.studentname="ashes"
# print("principal =",principal.collegename,"  ",principal.studentname)
# print("teacher =",teacher.collegename,"  ",teacher.studentname)
# print("acc=",acc.collegename," ",acc.studentname)

#  where we can declare static variable?
# inside a class but outside of method ,in a constructor by using class name ,in a instance method by using class name,
# in a class method using class name or cls varible, static method by using class Name


# how do we acsess static varible?
# inside instance method using self or class name,in a constructor by using class name, in a instance method by using class name 


#static method
# class student:  
#     #by using class name we can acess static method
#     @staticmethod #decoder
#     def personal(frist,last):
#         print("personal details",frist,last)
#     @staticmethod
#     def contract(mobile,roll):
#         print("contract details",mobile,roll)
# student.personal("krish","zode")
# student.contract(232447344,69)

#declaring instance varible inside a method
# class student:
#     def __init__(self,):#constructor
#         self.name="krish"
#         self.rollno=69  #declaring instance varible inside a constructor
#     def getdata(self):
#         self.mb=332324234 #declaring instance varible inside a method
# obj=student()
# obj.getdata()
# del obj.mb
# obj.branch="IT"  #adding instance varible by using object
# print(obj.__dict__)


# #wap to return multiple value at a time
# def arithmetic(val1,val2):#called function
#     add=val1+val2
#     sub=val1-val2
#     mul=val1*val2
#     div=val1/val2
#     return add,sub,mul,div


# val_1=int(input("enter value 1:"))
# val_2=int(input("enter value 2:"))
# result=arithmetic(val_1,val_2)  #calling function
# print("Results:",result)


# how many types of arguments we pass in function?
# 1. positional arguments   
# 2. keyword arguments
# 3. default arguments
# 4. variable length arguments/ variable number of argument

# # 1.positonal arguments
# def info(frist,last):
#     print(frist)
#     print(last)   #here  left value is assign to frist and right value is assign to last

# info("krish","zode")


# # 2.keyword arguments
# def info(frist,last):
#      print(frist)   
#      print(last)   #here argument,parameter name should be same

# frist="krish" 
# last="zode"
# info(frist,last)

## 3.default argument
# def cityname(city="nashik"):
#     print(city)
# cityname("mumbai")
# cityname("nagpur")
# cityname()

# # 4. variable length arguments/ variable number of argument
# def city(*name):
#     print(name)

# city("pune","nagpur","mumbai")

# wap to enter day name and check it is weekend or working day
# def days(day):
#     if day =="saturday" or  day=="sunday":
#         print( "weekend")
#     else:
#         print("weekday")

# day=input().lower()
# days(day)

# #wap to change cal with respect to total amount
# amt=int((input("enter amount to withdraw : ")))
# print("100 notes=" , amt//100)
# print("50 notes=" , (amt%100)//50)
# print("20 notes=" , ((amt%100)%50)//20)
# print("10 notes=" , (((amt%100)%50)%20)//10)
# print("5 notes=" , ((((amt%100)%50)%20)%10)//5)
# print("2 notes=" , (((((amt%100)%50)%20)%10)%5)//2)
# print("1 notes=" , ((((((amt%100)%50)%20)%10)%5)%2)//1)


# s="Python is a High Level programing Language"
# print(s.lower())
# print(s.upper())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())

