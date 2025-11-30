import math
import numpy as np

while True:
# # while True will continue the program until any error is raised or the user press 0 to exit the program.
# The whole program is idented with the identation of while loop.

    print("""
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exponent
6. Square root
7. Mean/average
8. Median
9. Mode

Type 0 for exit
""")
#for user to select any operation for simple calculation.

    i = int(input("Select an operation: "))
# user will enter the value of i to select the operation.

    if i == 0:
        print("Exitting...")
        break
# it will exit the program

    if i == 1:
        no1=float(input("Insert the value "))
        no2=float(input("Insert the value "))
        print("Result: ", no1+no2)
 
    elif i == 2:
        no1=float(input("Insert the value "))
        no2=float(input("Insert the value "))
        print("Result: ", no1-no2)
   
    elif i == 3:
        no1=float(input("Insert the value "))
        no2=float(input("Insert the value "))
        print("Result: ", no1*no2)
    
    elif i == 4:
        no1=float(input("Insert the value "))
        no2=float(input("Insert the value "))
        print("Result: ", no1/no2)
 
    elif i == 5:
        no1=float(input("Insert the value "))
        no2=float(input("Insert the power "))
        print("Result: ", no1**no2)
    
    elif i == 6:
        no1=float(input("Insert the value "))
        print("Result: ", math.sqrt(no1))

    elif i == 7:
                            # My own mistake.
        # no = int(input("Enter the values one by one and press 0 when finished: "))
        # while no > 0:
        #     def average(no):
        #         inp = int(input("Next value: "))
        #         total_no = [no + average()]
        #         print(total_no/len(total_no))
        # else:
        #     print(f"The average for the given values is: {average(no)}")
        numbers = []

        # Define the average function outside the loop
        def average(numbers):
            if not numbers:
                return 0
            return np.mean(numbers)

        no = int(input("Enter the values one by one and press 0 when finished: "))

        while no > 0:
            numbers.append(no)
            no = int(input("Next value: "))

        print(f"The average for the given values is: {average(numbers)}")
        
        while no > 0:
            numbers.append(no)
            no = int(input("Next value: "))

        print(f"The average for the given values is: {average(numbers)}")

    elif i == 8:        
        numbers = []

        # Define the average function outside the loop
        def average(numbers):
            if not numbers:
                return 0
            return np.median(numbers)

        no = int(input("Enter the values one by one and press 0 when finished: "))
        
        while no > 0:
            numbers.append(no)
            no = int(input("Next value: "))

        print(f"The average for the given values is: {average(numbers)}")

    elif i == 9:
        from scipy import stats
        numbers = []

        # Define the average function outside the loop
        def average(numbers):
            if not numbers:
                return 0
            return stats.mode(numbers)

        no = int(input("Enter the values one by one and press 0 when finished: "))

        while no > 0:
            numbers.append(no)
            no = int(input("Next value: "))

        print(f"The average for the given values is: {average(numbers)}")

    else:
        print("""
              Invalid input!""")
# else statement will be executed if the value for operations doesn't match.