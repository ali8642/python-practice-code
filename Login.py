user="ali8642ameen"
password="2468Ahmed"

id=str(input("Please enter your id: "))
user_pass=str(input("Please enter your password: "))

if id == user and user_pass != password:
    print("Invalid password.")
    
elif id != user and user_pass == password:
    print("Invalid username.")
     
elif id == user and user_pass == password:
    print("Successfully logged in.")
    
else:
    print("Invalid username and password.")
    