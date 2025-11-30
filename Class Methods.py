# from typing import Any


# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#     @classmethod
#     def fromStr(cls, string):
#         return cls(string.split("-")[0], string.split("-")[1])
    
# e1 = Employee("Ali", 120000)
# print(e1.name)
# print(e1.salary)

# string = str(input("Enter the name and salary. Use dash to split: "))
# e2 = Employee.fromStr(string)
# print(e2.name)
# print(e2.salary)


# class ParentClass:
#     def parent_method(self):
#         print("Parent method")
    
# class ChildClass(ParentClass):
#     name = "Ali"
#     def child_method(self):
#         print("Child method")
#         super().parent_method()
    
#     def parent_method(self):
#         print("Ali")
#         super().parent_method()
    
#     def __len__(self):
#         i = 0
#         for c in self.name:
#             i = i + 1
#             return i
    
#     def __str__(self):
#         return f"The name of child is {self.name}, str"

#     def __repr__(self) -> str:
#         return f"Childclass('{self.name}'), repr"

#     def __call__(self):
#         print("I am good with call function.")

# obj = ChildClass()
# obj.child_method()
# print(len(obj))
# print(str(obj))
# print(repr(obj))
# print(obj) # # returns str function
# obj() # # returns call function
