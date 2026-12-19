
# Username Validation System

username = input("Enter username: ")

if username.strip() == "":
    print("Invalid Username: Username cannot contain only spaces")

elif len(username) < 5:
    print("Invalid Username: Minimum 5 characters required")

elif username.lower() == "admin":
    print("Invalid Username: Admin username is not allowed")

else:
    print("Valid Username")
