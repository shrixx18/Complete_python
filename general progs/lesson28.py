# bank program

def show_balance(balance):
    print(f"Your balance is {balance:.2f}")
    print("-------------------------------")
    print()


def deposit():
    amount = float(input("enter an amount to deposit : "))
    if amount < 0:
        print("Thats not a valid amount !")
        return
    return amount


def withdraw(balance):
    amount = float(input("enter amount to withdraw"))
    if amount > balance:
        print("Insufficient balance")
        return
    return amount


def main():
    balance = 0
    is_running = True
    while is_running:
        print("welcome to Brahman Bank")
        print("1. Show Balance")
        print("2. Deposit to bank")
        print("3. Withdraw from bank")
        print("4. EXIT ")
        print()
        print("-------------------------")
        choice = input("enter your choice (1-4): ")
        if choice == '1':
            print()
            show_balance(balance)
            print()

        elif choice == '2':
            balance += deposit()

        elif choice == '3':
            balance -= withdraw(balance)

        elif choice == '4':
            is_running = False
            print("Have a nice day !")
        else:
            print("That is not a valid choice !")


print("-------------------------")


if __name__ == '__main__':
    main()
