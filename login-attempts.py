username = input("Enter username: ")
password = input("Enter password: ")

attempts = 3
while attempts != 0:
    login_user = input("""
LOGIN
> Enter your username:""")

    login_pass = input("> Enter your password: ")

    if login_user == username and login_pass == password:
        print("Login Successful")
        break

    else:
        attempts -= 1
        print("\nLogin Unsuccessful. Attempts Remaining: " + str(attempts))

else:
    print("Who are you?")
