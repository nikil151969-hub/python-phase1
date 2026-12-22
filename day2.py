#arthmetic operators
a = 20
b = 30
c = 98
print(a + b)
print(a - b)
print(a * b)
print(a ** b)
print(a / b)
print(a // b)
print(a % b)
print(a + b * c)
print((a + b ) * c)
#assignment operator
score = 10
print(score)
score += 3
print(score)
score -= 5
print(score)
score *= 9
print(score)
score /=2
print(score)
score //= 3
print(score)
#comparison operator
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)
print(a == b)
print(a != b)
#logical operators 
age = 20
print(age > 19 and age < 25)
print(age < 18 and age < 56)
print(not age > 18)
#type conversion
print(int("23") + 5)
print(float("89.89") + 1)
print(str (100) + "rupees")
print(bool(5) , bool("hi"))
print(bool(0) , bool(""))
#practise problem1
a = int(input("Enter first number"))
b = int(input("Enter second number"))
print("sum:" , a + b)
print("difference:" , a - b)
print("product:" , a * b)
print("division:" , a / b)
print("floor division:" , a // b )
print("remainder:" , a % b)
print("power:" , a ** b)
#practise problem2
minutes = int(input("enter number of minutes:"))
hours = minutes // 60
remaining_minutes = minutes % 60
print("hours :", hours)
print("remaining minutes :", remaining_minutes)
#practise problem3
number = int(input("Enter a number:"))
if number % 2 == 0:
    print("the number is even")
else:
    print("the number is odd")  
#practise problem4
celsius = float(input("enter the temperature in celcius:"))
farenheit = (celsius * 9/5 ) + 32
print("temperature in farenheit:" , farenheit)
#practise problem5
word = str(input("enter a word:"))
print(len(word))
print(word[0])
print(word[-1])
#practise problem6
print("Ha" * 5)
print("-" *25)
#practise problem7
principal = float(input("enter the principal amount:"))
rate = float(input("enter the rate of intrest:"))
time = float(input("enter the time in years:"))
intrest = (principal * rate * time) / 100
print("the simple intrest is:" , intrest)
#practise problem8
number = int(input("enter a number:"))
one = number // 10
two = number % 10
print(one)
print(two)