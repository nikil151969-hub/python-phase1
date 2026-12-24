# practise problem 1
number = float(input("enter a number:"))
if number > 0:
    print("the number is positive")
elif number < 0:
    print("the number is negative")
else:
    print("the number is zero")    
# practise problem 2
number = int(input("enter an number: "))
if number % 2 == 0:
    print("the number is even") 
else:
    print("the number is odd")
# practise  problem 3
age = int(input("enter your age: "))
if age >= 18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")
#practise problem 4
num1 = float(input("enter a number"))
num2 = float(input("enter another number"))
if num1 > num2:
    print("the greater is", num1)
elif num2 > num1:
    print("the greater is", num2)
else:
    print("both are same")
# practise problem 5
grade = float(input("Enter your grade: "))
if grade >= 90:
    print("A grade")
elif grade >= 75:
    print("B grade")
elif grade >= 50:
    print("C grade")
else:
    print("fail")
#practise problem 6
year = int(input("Enter a year: "))
if year % 400 == 0:
    print("it is a leap year")
elif year % 100 == 0:
    print("it is not a leap year")
elif year % 4 == 0:
    print("it is a leap year")
else:
    print("not a leap year")
#practise problem 7
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
if a >= b and a >= c:
    print(a , "is the largest number")
elif b >= a and b >= c:
    print(b , "is the greater number")
else:
    print(c , "is the greatest number")
#practise problem 8
username = input("Enter username: ")
password = input("Enter password: ")
if username == "admin" and password == "python123":
    print("login successful")
else:
    print("invalid credentials")
#practise problem 9
num = int(input("Enter a number: "))
if num % 3 == 0:
    print("Fizz")
elif num % 5 == 0:
    print("Buzz")
elif num % 3 == 0 and 5 == 0:
    print("FizzBuzz")
else:
    print("num")