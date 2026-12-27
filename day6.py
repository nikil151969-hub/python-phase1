# break
for i in range(1, 8):
    if i == 4:
        break
    print(i)
print("stopped")
# continue
for i in range(1, 6):
    if i == 6:
        continue
    print(i)
print("End")

# nested loops
for i in range(1, 4):
    for j in range(1, 5):
        print(i, j)
# patterns
for i in range(1, 5):
    print("#" * i)
# type 2
for i in range(1, 4):
    for j in range(1, i + 1):
        print(j, end="")
    print()
# pp 1
for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end="")
    print()
# pp2
n =int(input("Enter a number: "))
for i in range(1, n):
    for j in range(1, i + 1):
        print(j, end="")
    print()
# pp3
for i in range(1, 11):
    if i == 5:
        continue
    print(i)
# pp4
total = 0
while True:
    num = int(input("Enter a number(0 to stop): "))
    if num == 0:
        break
    total = total + num
print("sum:", total)
# pp5
for i in range(1, 4):
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
    print()
# pp6
n = 6
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))