def factorial (n):
    fact=1
    for i in range (1,n+1):
        fact=fact*i
    return fact 
num=int(input("enter the number:"))
result=factorial(num)
print(f"factorial of {num} is :{result}")
    
def simple_interest(p,t,r):
    si=(p*t*r)/100
    return si
p=float(input("enter the principle amount:"))
t=float(input("enter the Time:"))
r=float(input("enter the rate of interest:"))
result=simple_interest(p,t,r)
print(f"simple interest is :{result}")

square=lambda num:num*num
num1=int(input("enter the number:"))
print(f"square of {num1} is :{square(num1)}")

import mymath
a=int(input("enter the first number:"))
b=int(input("enter the seccond number :"))
print(f"Addition of {a} and {b} is :{mymath.add(a,b)}")
print(f"Subtraction of {a} and {b} is :{mymath.sub(a,b)}")
print(f"Multipliction of {a} and {b} is :{mymath.multi(a,b)}")
print(f"Division of {a} and{b} is :{mymath.div(a,b)}")