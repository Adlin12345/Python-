#num1=2
#num2=3
#print("adiition:",num1+num2)
#print("subtraction:",num1-num2)
#print("multiplication:",num1*num2)
#print("division:",num1/num2)
#print("remainder:",num1%num2)
#print("floor division:",num1//num2)
#print("exponent:",num1**num2)

#num1=int(input("enter the num1:"))
#num2=int(input("enter the num2:"))
#print(type(num1))
#print(type(num2))




# #num1=int(input("enter the num1:"))
# num2=int(input("enter the num2:"))
# # print("add:",num1+num2)
# print("sub:",num1-num2)
# print("product:",num1*num2)
# print("division:",num1/num2)
# print("floor division:",num1//num2)
# print("remainder:",num1%num2)
# print("exponent:",num1**num2)

# print(type(True))
# num1="adlin"
# num2="dona"
# print(num+num2)


# numb="adlin"
# num=True
# print(numb * num)

# st="adlin"
# dt=False
# print(st * dt)

# num1=True
# num2=True
# print(num1+num2)
# print(num1-num2)
# print(num1*num2)



# num1=True
# num2=False
# print(num1+num2)
# print(num1-num2)
# print(num1*num2)

#relational operator or comparison operator(it returns the boolean output)
# num1=int(input("enter the num1:"))
# num2=int(input("enter the num2:"))
# print(num1>num2)
# print(num1<num2)
# print(num1==num2)
# print(num1!=num2)
# print(num1>=num2)
# print(num1<=num2)

# num1=6
# num2=6
# if(num1<num2):
#     print("num2 is greater")
# elif(num1==num2):
#     print("numbers are equal")
     
# else:
#     print("num2 is not greater")

#assignment operator
# num=10
# num+=5
# print(num)

# num=10
# num-=5
# print(num)

# num=10
# num*=5
# print(num)

# num=10
# num/=5
# print(num)

# num=10
# num%=5
# print(num)

# num=10
# num//=5
# print(num)

# num=10
# num**=5
# print(num)

#logical operators
# a=15
# b=15
# print(a>b and a<b)
# print(a==b or a!=b)
# print(not a<b)

#membership operator
# num=[1,2,3,4]
# print(1 in num)
# print(2 not in num)
# print(5 not in num)

# veg=["carrot","potato","tomato"]
# print("carrot" in veg)
# print("rabbit" in veg)
# print("califlower" not in veg)

#identity operation means same memory location
# fruits="grapes"
# print(fruits is "grapes")
# print(fruits is not "papaya")

# a=[1,2,3]
# b=[1,2,3]
# c=a
# b=c
# print(c is a)
# print(b is a)
# print(a is not b)

#area of circle
# radius=int(input("enter the radius:"))
# float=3.14
# area=float*radius*radius
# print("the area of circle is:",area)

#swapping the numbers
# num1=int(input("enter the num1:"))
# num2=int(input("enter the num2:"))
# num1,num2=num2,num1
# print("the value of a is:",num1)
# print("the value of b is:",num2)

#find the modules of the numbers
# num1=int(input("enter the num1:"))
# num2=int(input("enter the num2:"))
# print("modules:",num1%num2)

#----------conditional statements----------------
#if 
# age=20
# if age>15:
#     print("she is eligible")

#if else:

#check whether the number is odd or even
# a=int(input("enter the num:"))
# if a%2==0:
#     print("the number is even")
# else:
#     print("the number is odd")

#if elif else statement
# marks=int(input("enter your marks:"))
# if marks>=90:
#     print("grade A+")
# elif marks>=80:
#     print("grade A")
# elif marks>=70:
#     print("grade B+")
# elif marks>=60:
#     print("grade B")
# elif marks>=50:
#     print("grade C")
# elif marks>=40:
#     print("grade D")
# else:
#     print("fail")

#check for the followinf conditions
# light=input("enter the colour:")
# if light=="green":
#     print("car is allowed to go")
# elif light=="yellow":
#     print("car has to wait")
# elif light=="red":
#     print("car has to stop")
# else:
#     print("unrecognised signal")

#check the student grades
# grade=input("enter your grade:")
# if grade=="A":
#     print("outstanding")
# elif grade=="B":
#     print("excellent")
# elif grade=="C":
#     print("very good")
# elif grade=="D":
#     print("good")
# elif grade=="E":
#     print("satisfactory")
# else:
#     print("unrecognised")

#nested if
# age=int(input("enter the age:"))
# has_id=True
# if age>=18:
#     if has_id:
#         print("id card entry allowed")
#     else:
#         print("id card entry not allowed")
# else:
#     print("age must be above 18")

#combining conditionals using "and"
# maths=int(input("enter maths marks:"))
# science=int(input("enter science marks:"))
# if maths>=40 and science>=50:
#     print("good")
# else:
#     print("satisfactory")

#combining conditional using "or"
# maths=int(input("enter maths marks:"))
# science=int(input("enter science marks:"))
# if maths>=40 or science>=50:
#     print("awarded")
# else:
#     print("not awarded")

#combining statements using "not"
# has_charger=False
# if not has_charger:
#     print("phone will be switch off")
# else:
#     print("put the charger")

#check whether the given number is positive or negative or zero
# number=int(input("enter the num:"))
# if number>0:
#     print("positive number")
# elif number<0:
#     print("negative number")
# else:
#     print("zero")

#find the largest number
# a=int(input("enter the num1:"))
# b=int(input("enter the num2:"))
# c=int(input("enter the num3:"))
# if a>b and a>c:
#     print("a is largest")
# elif b>a and b>c:
#     print("b is largest")
# else:
#     print("c is largest")

#find the salary with experiences
# salary=int(input("enter the salary:"))
# experience=int(input("enter the year of experience:"))
# if experience>15:
#     bonus=5000
#     currsal=salary+bonus
#     print("current salary:",currsal)
# elif experience>10:
#     bonus=4000
#     currsal=salary+bonus
#     print("current salary:",currsal)
# elif experience>5:
#     bonus=3000
#     currsal=salary+bonus
#     print("current salary:",currsal)
# else:
#     currsal=salary
#     print("current salary:",currsal)

#check whether the character is vowel or not
# ch=input("enter the character:")
# if ch=="A" or ch=="a" or ch=="E" or ch=="e" or ch=="I" or ch=="i" or ch=="O" or ch=="o" or ch=="U" or ch=="u":
#     print("the given character is vowel")
# else:
#     print("the given character is consanants")

#write a program to find the  random number using conditional statements

# import random
# number=random.randint(1,10)
# guess=int(input("enter your guess:"))
# if number==guess:
#     print("you guess the right number")
# elif number<=guess:
#     print("your guess is too low")
# else:
#     print("your guess is too high")
# print("Random number is:",number)

#find the random number using random.seed()
#random.seed() means if we give the random number it will give result like taking the lottery number but if you use the random.seed() it will give the fixed random number
import random
random.seed(15)
number=random.randint(1,10)
guess=int(input("enter your guess:"))
if number==guess:
    print("you guess the right number")
elif number<=guess:
    print("your guess is too low")
else:
    print("your guess is too high")
print("Random number is:",number)
