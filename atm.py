atm1 = int(input("Enter amount:"))

atm2 = int(input("Enter amount:"))

if atm1>atm2:

    if atm2%100==0:
        print("transaction succesful")
        print("balance amount")

    else:
        print("invalid amount")

else:
    print("insufficient amount")