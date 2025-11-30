
while True:
# while True will continue the program until any error is raised.

    i = int(input("Value please: "))
    
    while (i<12):
        i += 1
        if i == 9:
            continue
        print(i)