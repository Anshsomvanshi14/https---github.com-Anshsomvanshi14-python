balance = 5000
print("Welcome to ATM")
print("1. Check Balance")
print("2. Withdraw Money")
choice = int(input("Enter choice: "))
if choice == 1:
    print("Balance:", balance)
elif choice == 2:
    amount = int(input("Enter amount: "))
    print("Remaining:", balance - amount if 0 <= amount <= balance else "Insufficient Balance")
else:
    print("Invalid Choice")