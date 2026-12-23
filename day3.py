# slicing
name = "nikil"
print(name[0:3])
print(name[:3])
print(name[2:])
print(name[-4:])
print(name[:-4])
print(name[::-2])
print(name[1:4])
# string methods
text = "hi my name is vscode"
print(text.upper())
print(text.lower())
print(text.title())
print(text.replace("hi", "bye"))
print(text.count("m"))
print("hi" in text)
word = text.split()
print(word)
print(len(word))
# f-strings
name = "nikil"
age = 18
print(f"my name is {name} and my age is {age}")
print(f"and i willl be {age + 1} next year on march")
price = 29.9
print(f"the price is {price:.2f}")
# practise problem 1
name = input("enter your name:")
print(name.upper())
print(name.lower())
print(name.title())
# practise problem 2
name = input("enter your name:")
print(name[:3])
print(name[1:])
print(name[::-1])
# practise problem 3
sentence = input("enter an sentenece:")
print(len(sentence))
print(len(sentence.split()))
# practise problem 4
sentence = input("enter a sentence :")
word = input("enter a word: ")
print("the word repeated in the sentence is:", sentence.count(word), "times")
# practise problem 5
give_sentence = input("enter a sentnce: ")
print(give_sentence.replace(" ", "-"))
# practise problem 6
name = "nikil"
age = 21
print(f"Hello {name}, you will be {age} next year.")
# practise problem 7
price = float(input("give the price amount"))
qunatity = int(input("enter a quantity"))
total = price * qunatity
print(f"Total: {total:.2f}")
# practise problem 8
full_name = input("enter your full name")
parts = full_name.split()
first = parts[0].title()
last = parts[1].title()
print(f"{last},{first}")