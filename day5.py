
# range pr1
for i in range(3):
    print("Hello")
#pr2
for i in range(3):
    print(i)
#pr3
for i in range(1, 6):
    print(i)
#pr4
for i in range(5):
    print(i)
#pr5
for i in range(2, 5):
    print(i)
#pr6
total = 0
for i in range(1, 3):
    total = total + i
print(total)
# while pr1
count = 1
while count <= 5:
    print(count)
    count += 1    
#pp 2
n = int(input("enter a number: "))
for i in range(1, n + 1):
    print(i)
#
#pp3
n = int(input("enter a number: "))
total = 0
for i in range(1, n + 1):
    total = total + i
print(total)
# pp1
for i in range(1, 11):
    print(i)
# pp2
n = int(input("enter a number: "))
for i in range(1, n + 1):
    print(i)
# pp3
total = 0
for i in range(1, 5):
    total = total + i
print(total)
# problem 3, method 2
for i in range(1, 21):
    if i % 2 == 0:
        print(i)
# pp4
n = int(input("Enter a number: "))
total = 0
for i in range(1, n + 1):
    total = total + i
print(total)
# pp6
for i in range(2, 22, 2):
    print(i)
# pp7
for i in range(1, 11):
    if i % 3 == 0:
        print(i)
# pp 8
n = int(input("Enter a number:"))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
# pp9
word = input("enter a word: ")
for ch in word:
    print(ch)
# pp10
n = 10
while n > 0:
    print(n)
    n = n - 1
print("go!")
#while pp11
n = 10
while n > 0:
    print(n)
    n = n - 1
print("Go!")
# pp 12
n = int(input("Enter a number: "))
result = 1
for i in range(1, n + 1):
    result = result * i
print(result)
# pp13
n = int(input("Enter a number:"))
total = 0
while n > 0:
    digit = n % 10
    total = total + digit
    n = n // 10 
print(total)

