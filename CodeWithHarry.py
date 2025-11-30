# x = "My name is Khan.!!"
# print(x.endswith("!")

# def fec(x):
#     a = float(x) + 1
#     a /= 5
#     return a

# # #   Recursion
# # # recursion is calling out a function in itself.
# def factorial(n):
#     if (n == 0 or n == 1):
#         return 1
#     else:
#         return (n * factorial(n - 1))

# print(factorial(4))

# Finding Average

# def average(*numbers):
#     sum = 0
#     for i in numbers:
#         sum += i
#     print("The average for the values is: ", sum / len(numbers))

# average(2, 3, 4, 5)

#       Create a program capable of displaying questions to the user like KBC.
#       Use List data type to store the questions and their correct answers.
#       Display the final amount the person is taking home after playing the game.

#  #      f-strings
# letter = "Hey my name is {1} and I am from {0}"
# country= input("Where are you from? ")
# name = input("Enter your name: ")
# price = 49.10345

# print(letter.format(country, name))
# print (f"Hey my name is {name} and I am from {country}")
# print (f"We use f-strings like this: Hey my name is {{name}} and I am from {{country}}")
# txt = "For only {price:.2f} dollars!"
# .2f method allows only 2 integers after the decimal

# print(txt.format(price = 49.09999))
# can be written if the variable "price" is not defined.

#       docstring
# n = int(input("Obtained Marks: "))
# t = int(input("Total Marks: "))
# def percent(n, t):
#     '''takes the obtained marks and total marks and returns the percentage'''
#     method = n*100/t
#     per = f"You have obtained {method: .2f}% in your exams"
#     print(per)

# percent(n, t)
# print(percent.__doc__)

# client = {
#     'name': 'Harry',
#     'age': 24,
#     'eligible': True
# }
# # print(client.keys)
# # print(client.values)

# for key in client:
#   print(f"The value corresponding to the key {key} is {client[key]}.")
# print(client.items())
# for key, value in client.items():
#     print(f"The value corresponding to the key {key} is {value}.")

#       Exception handling
# try:
# num = int(input("Enter an integer: ")) I
# except ValueError:
# print("Number entered is not an integer.")

#       Finally statement with exceptions.
# def final():
#   try:
#       l = [1, 5, 7, 9]
#       i = l[input("Enter any base prime number: ")]
#       print(i)
#       break
#   except:
#       print("You entered the wrong value.")
# #   finally:
# #       print("Check the value you entered.")

# # final()

# # #       Custom error
# # a = int(input("Enter number between 5 and 9: "))

# # if (a<5 or a>9):
# #     raise ValueError("You entered the wrong value.")

# #       KBC Game
# questions = [
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
#     [
#         "Which language was used to create fb?", "Python", "French", "JavaScript",
#         "Php", "None", 4
#     ],
# ]

# levels = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000]
# money = 0
# for i in range(0, len(questions)):

#     question = questions[i]
#     print(f"\n\nQuestion for Rs. {levels[i]}")
#     print(f"a. {question[1]}          b. {question[2]} ")
#     print(f"c. {question[3]}          d. {question[4]} ")
#     reply = int(input("Enter your answer (1-4) or  0 to quit:\n" ))
#     if (reply == 0):
#         money = levels[i-1]
#         break
#     if(reply == question[-1]):
#         print(f"Correct answer, you have won Rs. {levels[i]}")
#     if(i == 4):
#         money = 10000
#     elif(i == 9):
#         money = 320000
#     elif(i == 14):
#         money = 10000000
#     else:
#         print("Wrong answer!")
#         break 

# print(f"Your take home money is {money}")



# # Write a python program to translate a message into secret code language. Use the rules below to translate normal English into secret code language

# Coding:
# if the word contains atleast 3 characters, remove the first letter and append it at the end
#   now append three random characters at the starting and the end
# else:
#   simply reverse the string

# Decoding:
# if the word contains less than 3 characters, reverse it
# else:
#   remove 3 random characters from start and end. Now remove the last letter and append it to the beginning

# Your program should ask whether you want to code or decode


# #      Enumerate Function
# The enumerate function iterates through each item in an array, providing both the index of the item and the item itself for each iteration.
# marks = [54, 68, 45, 99, 55, 34, 21]
# index = 0
# for index, mark in enumerate(marks):
#     print(mark)
#     if (index == 3):
#         print("Awesome Bro!")

# lst = ["Which language was used to create fb?", "Python", "French", "JavaScript", "Php", "None", 4]
# print(lst[-1])


# #                  Failure for the secret language

# for random three values
# import random
# import string

# def random_str(length):
#     return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

# rnd = [random_str(3) for _ in range(2)]

# print(rnd)

# operation = input('''
# Select the Operation:
# 1. Code
# 2. Decode
# ''')
# text = str(input("Enter the text: "))
# words = text.split()
# nword = []
# for word in words:
#     if operation == 1 and len(word) >= 3:
#         a = str(rnd[0])
#         b = str(rnd[1])
#         nword.append(a + word[1:] + word[0] + b)
#         print(nword)
#     elif len(word) < 3:
#         a = str(rnd[0])
#         b = str(rnd[1])
#         x = a + word[-1] + word[0] + b
#         nword.append(x)
#         print(nword)
#     else:
#         pass
# for word in words:
#     if operation == 2:
#         de = word[3:-4]
#         denew = de[-1] + de[:-1]
#         nword.append(denew)
#     else:
#         nword.append(word[::-1])
#         print(" ".join(nword))


#  #             The code created by Gemini for secret language.

# print('''
#         choose operation
#         1. encode
#         2. decode
#       ''')
# text = str(input("Enter the text: "))
# operation = input("Enter the operation: ")
# def encode_decode(text, operation):
#   """Encodes or decodes a message based on the operation.

#   Args:
#       text: The text to encode or decode.
#       operation: 1 for encoding, 2 for decoding.

#   Returns:
#       The encoded or decoded message.
#   """

#   words = text.split()
#   nword = []
#   for word in words:
#     if len(word) >= 3:
#       if operation == 1:
#         # Encode: shb + word[1:] + word[0] + chd
#         nword.append(f"shb{word[1:]}{word[0]}chd")
#       else:
#         # Decode: extract characters between positions 3 and -3, reverse
#         nword.append(word[3:-3][::-1])
#     else:
#       # Reverse words less than 3 characters
#       nword.append(word[::-1])
#   # Remove extra space before decoded message (if any)
#   if operation == 2 and nword[0] == '':
#     nword.pop(0)
#   return " ".join(nword)

# # Example usage (encoding)
# encoded_message = encode_decode("This is a secret message", 1)
# print(encoded_message)  # Output: shbhis t saecret messaechd

# # Example usage (decoding)
# decoded_message = encode_decode("shbhis t saecret messaechd", 2)
# print(decoded_message)  # Output: This is a secret message

# # WRITING A FILE

# f = open('myfile.txt', 'a')
# f.write('Hello, world!')
# f.close()

# with open('myfile.txt', 'a') as f:
#   f.write("Hey I am inside with")


# # READING A FILE

# with open('Python\Grades.txt', 'r') as f:
#     i = 0
#     while True:
#         line = f.readline()
#         print(line)
#         i = i + 1
#         if not line:
#             break
#         m1 = int(line.split(",")[0])
#         m2 = int(line.split(",")[1])
#         m3 = int(line.split(",")[2])
#         print(f"Grade of student {i} is {m1}")
#         print(f"Grade of student {i} is {m2}")
#         print(f"Grade of student {i} is {m3}")
# f.close()


# #   Write a python program to read a text file and print all the lines of the file.

# with open('myfile.txt', 'w') as f:
#     line = ['line 1 \n', 'line 2 \n', 'line 3 \3']
#     f.writelines(line)
#     f.close()

# with open('myfile.txt', 'r') as f:
#     print(type(f))
#     # # skip to the 9th bytes
#     f.seek(9)
#     # # print the index of the current position in bytes
#     print(f.tell())
#     # # print 5 bytes after the 9th
#     print(f.read(5))

# with open('myfile1.txt', 'w') as f:
#     f.write("Hello World!")
#     # # keep only 5 bytes in the file after the current byte.
#     f.truncate(5)
#     f.close()

# with open('myfile1.txt', 'r') as f:
#     print(f.read())

# # Lambda Function
# sqr = lambda x: x**2
# print(sqr(2))

# # # printing triangle and cone
# def print_triangle(rows):
#     for i in range(1, rows + 1):
#         print(" " * (rows - i) + "*" * (2 * i - 1))
# # # if string multipy with a number, it returns a product of only string values.
# # # Change this value to adjust the size of the triangle

# def print_cone(rows):
#     for i in reversed(range(1, 5)):
#         print(" " * (rows) + "*" * (2 * i - 1))
#         rows += 1

# print_triangle(5)
# print_cone(1)

# # # HIGHEST ORDER FUNCTION
# def square(x):
#     return x**2
# k = [1, 2, 3, 4, 5, 6]

# def filterate(a):
#     return a>2

# map_k = list(map(square, k))
# filter_k = list(filter(filterate, k))

# from functools import reduce
# # # # importing from function tools
# def sum(x, y):
#     return x + y
# reduce_k = reduce(sum, k)
# print(map_k)
# print(filter_k)
# print(reduce_k)


# # # Decorators
# # # Greet function

# def greet(fx):
#     def mfx():
#         print("Hello")
#         fx()
#         print("Bye")
#     return mfx

# @greet
# def intro():
#     print("I am a function")

# intro()


# # # Getters and Setters

# class MyClass:
#   def __init__(self, value):
#       self._value = value
    
#   def show(self):
#     print(f"Value is {self._value}")
    
#   @property
#   def ten_value(self):
#       return 10* self._value
    
#   @ten_value.setter
#   def ten_value(self, new_value):
#       self._value = new_value/10

# obj = MyClass(10)
# obj.ten_value = 67
# print(obj.ten_value)
# obj.show()



# # # # Acces Specifiers

# class Student:
#     def __init__(self):
#         self._name = "Harry"

#     def _funName(self):      # protected method
#         return "CodeWithHarry"

# class Subject(Student):       #inherited class
#     pass

# obj = Student()
# obj1 = Subject()
# print(dir(obj))

# # calling by object of Student class
# print(obj._name)      
# print(obj._funName())     
# # calling by object of Subject class
# print(obj1._name)    
# print(obj1._funName())


# # # # Instance and Class Variables

# class Employee:
#   companyName = "Apple"
#   noOfEmployees = 0
#   def __init__(self, name):
#     self.name = name
#     self.raise_amount = 0.02
#     Employee.noOfEmployees +=1
#   def showDetails(self):
#     print(f"The name of the Employee is {self.name} and the raise amount in {self.noOfEmployees} sized {self.companyName} is {self.raise_amount}")

# # Employee.showDetails(emp1)
# emp1 = Employee("Harry")
# emp1.raise_amount = 0.3
# emp1.companyName = "Apple India" 
# emp1.showDetails()
# Employee.companyName = "Google"
# print(Employee.companyName)

# emp2 = Employee("Rohan")
# emp2.companyName = "Nestle"
# emp2.showDetails()


# # # # Library Class

# class Library:
#   def __init__(self):
#     self.noBooks = 0
#     self.books = []
    
#   def addBook(self, book):
#     self.books.append(book)
#     self.noBooks = len(self.books)

#   def showInfo(self):
#     print(f"The library has {self.noBooks} books. The books are")
#     for book in self.books:
#       print(book)


# l1 = Library()
# l1.addBook("Harry Potter1")
# l1.addBook("Harry Potter2")
# l1.addBook("Harry Potter3")
# l1.showInfo()
