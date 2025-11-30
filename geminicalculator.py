import math
import numpy as np

while True:
    # User interface for selecting operation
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
    10. Standard Deviation
    11. Variation
    12. Percentile
    13. 
        
    Type 0 for exit
    """)

    # Get user input for operation selection
    try:
        i = int(input("Select an operation: "))
    except ValueError:
        print("Invalid input. Please enter a number between 0 and 12.\n")
        continue  # Skip to the next iteration of the loop

    # Exit the program
    if i == 0:
        print("Exiting...")
        break

    # Perform calculations based on user selection
    try:
        if i == 1:
            no1 = float(input("Insert the first value: "))
            no2 = float(input("Insert the second value: "))
            print("Result:", no1 + no2)

        elif i == 2:
            no1 = float(input("Insert the first value: "))
            no2 = float(input("Insert the second value: "))
            print("Result:", no1 - no2)

        elif i == 3:
            no1 = float(input("Insert the first value: "))
            no2 = float(input("Insert the second value: "))
            print("Result:", no1 * no2)

        elif i == 4:
            no1 = float(input("Insert the first value: "))
            no2 = float(input("Insert the second value: "))
            if no2 == 0:
                raise ZeroDivisionError("Error: Division by zero is not allowed.")
            print("Result:", no1 / no2)

        elif i == 5:
            no1 = float(input("Insert the base value: "))
            no2 = float(input("Insert the power: "))
            print("Result:", no1 ** no2)

        elif i == 6:
            no1 = float(input("Insert the value: "))
            if no1 < 0:
                raise ValueError("Error: Square root of a negative number is not allowed.")
            print("Result:", math.sqrt(no1))

        elif i == 7:
            numbers = []
            while True:
                no = float(input("Enter a value (or 0 to finish): "))
                if no == 0:
                    break
                numbers.append(no)
            if not numbers:
                print("Error: No values entered for average calculation.")
            else:
                print("The average for the given values is:", np.mean(numbers))

        elif i == 8:
            numbers = []
            while True:
                no = float(input("Enter a value (or 0 to finish): "))
                if no == 0:
                    break
                numbers.append(no)
            if not numbers:
                print("Error: No values entered for median calculation.")
            else:
                print("The median for the given values is:", np.median(numbers))

        elif i == 9:
            from scipy import stats
            numbers = []
            while True:
                no = float(input("Enter a value (or 0 to finish): "))
                if no == 0:
                    break
                numbers.append(no)
            if not numbers:
                print("Error: No values entered for mode calculation.")
            else:
                print("The mode for the given values is:", stats.mode(numbers)[0])  # Get the first mode

        elif i == 10:
            numbers = []
            while True:
                no = float(input("Enter a value (or 0 to finish): "))
                if no == 0:
                    break
                numbers.append(no)
            if not numbers:
                print("Error: No values entered for median calculation.")
            else:
                print("The standard deviation for the given values is:", np.std(numbers))
            # The standard deviation is how much values are spread out from the mean, it is represented by sigma and can be obtained from the square of the the variance.

        elif i == 11:
            numbers = []
            while True:
                no = float(input("Enter a value (or 0 to finish): "))
                if no == 0:
                    break
                numbers.append(no)
            if not numbers:
                print("Error: No values entered for median calculation.")
            else:
                print("The variance for the given values is:", np.var(numbers))
            # The variance is how much each value is spread out from others, it is the the square of sigma .

        elif i == 12:
            numbers = []
            while True:
                no = float(input("Enter a value (or 0 to finish): "))
                if no == 0:
                    break
                numbers.append(no)
            if not numbers:
                print("Error: No values entered for median calculation.")
            else:
                percentage = float(input("Enter the percentage for the given values: "))
                print("The percentile for the given values is:", np.percentile(numbers, percentage))
            # The percentile is the value that describes the given percentage of the set of data.
            # It requires two arguments, one is the set of data and the second is the percentage.

        else:
            print("Invalid input!\n")

    except (ValueError, ZeroDivisionError) as e:
        print(f"Error: {e}\n")  # Print a more informative error message
