num = input("type a number. \n")
num = int(num)
if num % 2 == 0:
    print(f"{num} is an even number")
elif num % 5 == 0:
    print(f"{num}is divisible by 5")
else:
    print(f"{num} is an odd number")
    print("Done .")

"""
Filename: simple_calculator.py
Author: <montecinos , oscar>
Created: <9/4/25>
Instructor: Holtslander
"""


print("hello this is simple calculater this program is about inputs and does operations")
num1 = input("please input your first number without any comas.\n")
op = input("please input your operator")
num2 = input("please input your second number without any comas.\n")

num1 = int(num1)
num2 = int(num2)


print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")

print(f"thank you for using simple calculater ")