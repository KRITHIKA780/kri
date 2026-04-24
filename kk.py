# Program to find the greatest of two numbers

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > num2:
    greatest = num1
elif num2 > num1:
    greatest = num2
else:
    greatest = num1  # Both are equal

print(f"The greatest number is: {greatest}")