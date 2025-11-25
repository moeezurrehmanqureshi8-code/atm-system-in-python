Pin = input("Enter Pin:")

if Pin == "9376":
    print("Welcome to Fly Bank")
    print("1. Balance Inquiry")
    print("2. Withdraw cash")
    Balance = 50000
    User = input("Select option (1/2):")

    if User == "1":
        print("Your Balace is",Balance)
    elif User == "2":
        print("Withdraw cash")
        amount=int(input("Enter amount to Withdraw:"))
        if amount <= Balance:
            Balance-=amount
            print("please collect you money: Rs.",(amount))
            print("Your remaining Balance is: Rs.",(Balance))
            receipt=input("Do you want a receipt (Yes/no):")
            if receipt.lower() == "yes":
                print("printing your receipt")
            print("Thanks for using the Fly bank")
        else:
            print("Insufficient Balance")
    else :
        print("Invalid option")
else:
   print("Incorrect pin")

        




