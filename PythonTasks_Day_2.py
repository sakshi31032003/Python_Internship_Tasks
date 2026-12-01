#Q2] Write programs using variables, operators, conditions, and loops.
#A] Variables
name = "Sakshi"
age = 23
city = "Pune"

print("Name:", name)
print("Age:", age)
print("City:", city)

#B] Operators
a = 20
b = 10

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)

#C] Conditional Statements
marks = 75

if marks >= 40:
    print("Student is Pass")
else:
    print("Student is Fail")

#D] Loops
for i in range(1, 6):
    print(i) 

#Q3] Practice programs such as:
#1] Check whether a number is even or odd.  
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

#2] Find the largest of three numbers.   
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("First number is largest:", a)
elif b >= a and b >= c:
    print("Second number is largest:", b)
else:
    print("Third number is largest:", c)

#3] Calculate factorial.
number = int(input("Enter a number: "))
factorial = 1

for i in range(1, number + 1):
    factorial = factorial * i

print("Factorial:", factorial)

#4] Check whether a number is Prime.
number = int(input("Enter a number: "))

if number <= 1:
    print("Not a Prime Number")
else:
    for i in range(2, number):
        if number % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")

#5] Reverse a Number.
number = int(input("Enter a number: "))
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10

print("Reversed Number:", reverse)  

#6] Print Multiplication Tables.
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)

