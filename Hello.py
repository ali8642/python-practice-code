print("Hello World!")


# class Address:
#     def __init__(self, street, city, state, zipcode):
#         self.street = street
#         self.city = city
#         self.state = state
#         self.zipcode = zipcode


# class Person:
#     species = "Human"
#     def __init__(self, name, age, gender, address):
#         self.name = name
#         self.__age = age #double underscore makes the attribute private
#         self.gender = gender
#         self.address = address

    # def info(self):
#         print(f"Name: {self.name}, Age: {self.__age}, Gender: {self.gender}, Species: {self.species}")
#         print(f"Address: {self.address.street}, {self.address.city}, {self.address.state}, {self.address.zipcode}")

#     def calculate_age_in_days(self):
#         age_in_days = self.__age * 365
#         print(f"{self.name} is {age_in_days} days old.")
    
#     # getter
#     def get_age(self):
#         return self.__age
    
#     # setter
#     def set_age(self, age):
#         self.__age = age

#     def work(self):
#         print(f"{self.name} is working.")

#     def __str__(self):
#         return f"Name: {self.name}, Age: {self.age}, Gender: {self.gender}, Species: {self.species}"

#     def __eq__(self, other):
#         return self.name == other.name and self.age == other.age and self.gender == other.gender
    


# address = Address("Street 13", "Karachi", "Sindh", "75120")
# person = Person("Ali", 21, "Male", address)
# person.info()
# person.calculate_age_in_days()



# class Student(Person):
#     def __init__(self, name, age, gender, grade, school):
#         super().__init__(name, age, gender)
#         self.grade = grade
#         self.school = school

#     def info(self):
#         print(f"Name: {self.name}, Age: {self.age}, Gender: {self.gender}, Grade: {self.grade}, School: {self.school}")

#     @classmethod
#     def calculate_age_in_days(cls, age):
#         # Adjust for school days
#         return age * 180
    
#     def study(self):
#         print(f"{self.name} is studying.")


import matplotlib.pyplot as plt
import numpy as np

xpoints = np.array([0, 1.5, 2.2, 3, 4, 5, 6])
ypoints = np.array([21,54,62,12,91,23,44])
plt.subplot(2, 3, 1)
plt.plot(xpoints, ypoints, "o:", mec = "red", ms = 5)
plt.xlabel("price")
plt.ylabel("Expenditure")
plt.title("Consumption Model")

x = np.random.randint(100, size=(100))
y = np.random.randint(100, size=(100))
colors = np.random.randint(100, size=(100))
sizes = 10 * np.random.randint(100, size=(100))
plt.subplot(2, 3, 2)
plt.scatter(x, y, c = colors, s = sizes, cmap = "nipy_spectral", alpha = 0.5)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Scatter Plot")

xa = np.array(["Alpha", "Beta", "sigma"])
yb = np.array([230, 549, 122])
plt.subplot(2, 3, 3)
plt.bar(xa, yb, width = 0.3, color = "hotpink")

xs = np.array(["Faja", "Maja", "Raja"])
yd = np.array([321, 93, 943])
plt.subplot(2, 3, 4)
plt.barh(xs, yd, color = "red", height = 0.6)

h = np.random.normal(170, 10, 250) 
# normal data distribution, 170 is the mean value and 10 is the standard deviation
# np.random.uniform() can also be used
plt.subplot(2, 3, 5)
plt.hist(h, color = "m")

p = np.array([170, 10, 250, 159, 234, 54])
plabels = ["APS", "FHS", "ACI", "PSP", "TTU", "SPI"]
pexplode = [0.2, 0, 0, 0.1, 0, 0]
pcolors = ["hotpink", "black", "r", "b", "g", "violet"]
plt.subplot(2, 3, 6)
plt.pie(p, labels = plabels, startangle = 90, explode = pexplode, colors = pcolors, shadow = True)
plt.legend(title = "Budget Constraints")

plt.colorbar()
plt.suptitle("Matplotlib")
plt.show()

