bal = 10000

while True:
    print('''\n\nType a number to continue
1. Withdraw
2. Check Balance
3. Exit''')
    prompt = input("> ")

    if prompt == "1":
        print("Enter the amount or type back: ")
        print("-Back")
        withdraw = input("> ")

        if withdraw.lower() == "back":
            continue

        if not withdraw.isdigit():
            print("Enter only valid digits")
            continue

        if int(withdraw) > bal:
            print("You do not have enough balance")
            print("Press enter to go back")
            x = input(">")

        else:
            bal -= int(withdraw)
            print(f"Please collect your money: ${int(withdraw)}")
            print(f"Remaining Balance: ${bal}")

    elif prompt == '2':
        print(f"Your current balance is ${bal}")
        print('Press enter to go back')
        back3 = input(">")

    elif prompt == '3':
        print("Goodbye")
        break

    else:
        print("Enter only valid characters")







