while True:

    password = input("Enter password: ")

    if len(password) < 8:
        print("Password: Weak. too short")
    elif not any(char.isdigit() for char in password):
        print("Password: Weak. doesn't contain number")
    elif password.islower():
        print("Password: Weak. doesn't contain uppercase letter")
    elif password.isupper():
        print("Password doesn't contain lowercase letter")
    else:
        print("Password: Strong")