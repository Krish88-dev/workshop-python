# a=[1,2,3]#o(1)
# b=[2,3]#o(1)
# c=[]#o(1)
# for i in b:#o(n)
#     if i in a and i not in c:#o(1)
#         c.append(i)
# print(c)


# a=list(map(int,input().split()))#o(n)
# for i in a:#o(n)
#     if i==0:
#         a.remove(i)
#         a.append(i)
# print(a)

#intersection of 3 element
# a=[1,2,3]
# b=[2,3,4]
# c=[3,3,5]
# d=[]
# for i in a:
#      if i in b and i in c and i not in d:
#           print(i)

# count consecutive 1
# a=[1,1,1,0]/wrong
# count=0
# for i in a:
#     if i==1 and i+1==1:
#         count+=1
# print(count)

# # product of array
# a=[1,2,3,4]
# mul=1
# b=[]
# for i in a:
#     mul=mul*i
# for j in a:
#     b.append(mul//j)
# print(b)

# array rotation by 2
# a=[1,2,3,4,5]
# k=2
# print(a[-k:]+a[:-k])

# a=[1,2,3,4,5,6,7,8,9]
# a[::2]=10,20,30,40,50,60  #1,2,10,3,20,5,30,6,40,8,50,9 .60 ke liye jagah nahi hai
# print(a)

# a=[1,2,3,4,5]
# print(a[3:0:-1])  #op-[4,3,2]  starting se 0, end mai 1 pr rukega
  
# def func(value, values):
#     var=1
#     values[0]=44  # value change hogi list ki 1 ki jagah 44 aa jayega
# t=3
# v=[1,2,3]
# func(t,v)
# print(t,v[0])  

# arr=[[1,2,3,4],
#      [4,5,6,7],
#      [8,9,10,11],
#      [12,13,14,15]]
# for i in range(0,4): #i bs row pr kaam krta 2d array mai pop last ka element delete krta ans 4 ,7,11,1 ayega
#     print(arr[i].pop())

# def f(i,values=[]):
#     values.append(i)
#     print(values)  #values add hoti rahegi 
# f(1)
# f(2)
# f(3)

# a=[1,2,3,4,5,6]
# for i in range(1,6):#2 3 4 5 6 6  
#     a[i-1]=a[i]
# for i in range(0,6):
#     print(a[i],end=" ")

# a={(1,2):1,(2,3):2,(4,5):3}
# print(a[4,5])  #3

# a={'a':1,'b':2,'c':3}
# print(a['a','b']) #cannot access more than 1 key at a time  key error 

# fruit={}
# def addone (index):
#     if index in fruit:
#         fruit[index]+=1
#     else:
#         fruit[index]=1  
# addone('Apple')   #3
# addone('Banana')
# addone('apple')
# print(len(fruit))

# arr={}
# arr[1]=1
# arr['1']=2  # {1:2, '1':2} 
# arr[1]+=1
# print(arr)
# sum=0
# for k in arr:
#     sum+=arr[k] # access key frist then value 2+2=4
# print(sum)


# arr={}
# arr[1]=1
# arr['1']=2  # {1:1, '1':2 , 1.1:4} 
# arr[1.1]=4
# print(arr)
# sum=0
# for k in arr:
#     sum+=arr[k] # access key frist then value 2+2=4
# print(sum)

# dict={}
# dict[(1,2,3)]=8
# dict[(4,2,1)]=10
# dict[(1,2)]=12
# sum=0
# for k in dict:
#     sum+=dict[k]
# print(sum)
# print(dict)

# dict={'c':97,'a':96,'b':98}
# for _ in sorted(dict):
#     print(dict[_])

# var=23  # id fuction return address
# pi=3.14
# name='krish'
# status=True
# print(id(var))
# print(id(pi))
# print(id(name))
# print(id(status))

# math=50
# chem=50
# phy=50
# english=60
# print(id(math))
# print(id(chem))
# print(id(english))

# print(int(3.14))
# # print(int(10+5j))
# print(int(True))
# print(int(False))
# print(int("12"))
# #print(int("12.1"))

# print(float(3.14))
# #print(float(10+5j))
# print(float(True))
# print(float(False))
# print(float("12"))
# print(float("12.1"))

# print(complex(3.14))
# print(complex(10+5j))
# print(complex(True))
# print(complex(False))
# print(complex("12"))
# print(complex("12.1"))
# #print(complex("name"))

# print(bool(3.14))
# print(bool(10+5j))
# print(bool(True))
# print(bool(False))
# print(bool("12"))
# print(bool("12.1"))
# print(bool(0))
# print(bool())
# print(bool("0"))


#rstrip()==to remove spaces at right hand side
#lstrip()==to remove spaces at left hand side
#strip()==to remove spaces at both  side
# program=input("enter your language ")
# name=program.strip()
# if name=='python':
#     print(name)
# elif name=='java':
#     print(name)
# elif name=='cpp':
#     print(name)
# else:
#     print("wrong programming language")

# x=['A','B','C']
# y=['A','B','C']
# z=[1,2,3,4]
# print(x==y)
# print(x==z)
# print(x!=z)

# a=50
# b=30
# c=20
# d=10
# print((a+b)*c/d)#160.0
# print((a-b)*(c/d))#40.0
# print(a+(b*c)/d)#110

# for i in range(1,11):
#     print(i*2,' ',i*3,' ',i*4,' ',i*5)
# print()
# for i in range(1,11):
#     print(i*12,' ',i*13,' ',i*14,' ',i*15)

p1=int(input())
p2=int(input())
p3=int(input())
total=p1+p2+p3
percent=total/3.0
print("total marks = ",total)
print("percentage ",percent)
gender = input("enter gender M/F")
if percent >=65 and gender == "M":
    print("eligible")
else:
    print("not eligible")