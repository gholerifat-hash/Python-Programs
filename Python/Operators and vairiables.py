# -*- coding: utf-8 -*-
"""
Created on Wed Feb 11 11:33:27 2026

@author: hirwa
"""
#User input
user_input1=int(input("Enter a number:"))
print(user_input1+5)

#Operators
print(9*4)
print(9+4)
print(9-4)
print(9/4)
print(9%4)
print(9//4)

#Calculate if the candidate is eligible to vote.

Age_of_candidate=int(input("Enter your Age:"))
if Age_of_candidate >18:
     print("Congrats! Your are Eligible to vote!!")
elif Age_of_candidate ==18:
     print("Great!! You Are eligible from this year to Vote!!")
else:
     print("Sorry!! you are Not Eligible to vote")
     
#Assignment Operators
 
a=5
b=10
a+=2 
print(a)
b-=3
print(b)

#List Exaamples
number=[1,2,3,5,7]
print(3 in number)
print(10 in number)
print(10 not in number)

#String
text="Python Programming"
print("Python" in text)
print("Java"in text)
print("gram" in text)

#Tuple
t=(20,30,40)
print(20 in t)
print(50 in t)
print(50 not in t)

#Sets
s={"Python is easy"}
print("Pyhton"in s)
print("Python is easy"in s)

#Identify operators check whether two varialbes refers to same object in memory.
a=10
b=10
print(a is b)
print(a==b)

x=[1,2,3]
y=[1,2,3]
print(x is y)
print(x==y)
 
# Is not Example
a1="Hello"
b1="Hello"
print(a1 is not b1)

#False response
print(a1 is b1)
print(a1==b1)

#bitwise operators work on the binary(bit) representation of integer.
#Operators Symbol

a=1 #1
b in (a) #---> Conversion to binary number
a=6
b in (6)
b=3
b in (3)
b in (3)
print(a & b) #2
print(b in (a), b in (b))
print(a/b)
print(a^b)
print(~a)#-7(bitwise NOT in two complement)
print(a<<1)
print(a>>1)
