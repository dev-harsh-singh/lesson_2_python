# by default input variable take values in sreing formate
a = input("Enter the first number: ")
b = input("Enter the second number: ")
print("your first number is ",a)
print("your second number is ",b)
# by adding two sring in python it will concatniate those two variables
print("join first and second number is ",a+b)

# Python program to add two numbers

# for take integer value or any other type of value we have to use type converter before using input
c = int(input("Enter the first number: "))
d = int(input("Enter the second number: "))
print("your first number is ",c)
print("your second number is ",d)
print("sum of first and second number is ",c+d)

# python program to find remainder when a number is divided by z.
# solving this by using above variable
print("Remender is ",c % d)

# Check the type of variable assigned using input () function.
e = type(a) , type(c)
print("type of variable a and c is ", e)