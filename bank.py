

class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully ✅")
        else:
            print("Deposit amount must be greater than 0 ❌")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance ❌")
        elif amount <= 0:
            print("Withdrawal amount must be greater than 0 ❌")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully ✅")

    def check_balance(self):
        print(f"\nAccount Holder: {self.account_holder}")
        print(f"Available Balance: ₹{self.balance}\n")



account1 = BankAccount("Geetesh", 5000)

while True:
    print("\n--- Bank Menu ---")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Show Account Balance")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        amount = float(input("Enter amount to deposit: "))
        account1.deposit(amount)

    elif choice == '2':
        amount = float(input("Enter amount to withdraw: "))
        account1.withdraw(amount)

    elif choice == '3':
        account1.check_balance()

    elif choice == '4':
        print("Thank you for banking with us 😊")
        break

    else:
        print("Invalid choice ❌ Please try again.")
