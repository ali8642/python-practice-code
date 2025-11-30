import math

x = int(input("enter obtained marks: "))
y = int(input("enter total marks: "))
z = int(x * 100 / y)
print("Your percentage is ", z)

# #The percentage is in integer type with no decimal.
# Now finding the percentage through if else statement.
if z >= int(80) and z <= int(100):
    print("and your grade is: A+")
    
elif z >= int(70) and z <= int(79):
    print("and your grade is: A")
    
elif z >= int(60) and z <= int(69):
    print("and your grade is: B")
    
elif z >= int(50) and z <= int(59):
    print("and your grade is: C")
    
elif z >= int(40) and z <= int(49):
    print("and your grade is: D")
    
else:
    print("Fail")
    