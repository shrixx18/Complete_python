# slot machine
import random


def spin_row():
    symbols = [' 🍒 ', ' 🍉 ', ' 🍋 ', ' 🔔 ', ' ⭐ ']
    # for every iteration in range three
    results = [random.choice(symbols) for _ in range(3)]
    return results


def print_row(row):
    print("-------------------")
    print(" | ".join(row))
    print("-------------------")


def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 3
        elif row[0] == '🍉':
            return bet * 4
        elif row[0] == '🍋':
            return bet * 5
        elif row[0] == '🔔':
            return bet * 6
        elif row[0] == '🍉':
            return bet * 10
    return 0


def main():
    balance = 100

    print("************************")
    print("welcome to python slots")
    print("Symbols : 🍒 🍉 🍋 🔔 ⭐")
    print("************************")

    while balance > 0:
        print(f" current balance : {balance}")
        bet = input("Enter your bet amount : ")
        if not bet.isdigit():
            print("Please enter a valid number ")
            continue

        bet = int(bet)
        if bet > balance:
            print("insufficient funds")
            continue

        if bet <= 0:
            print("Bet must be greater than Zero ! you fool ")
            continue

        balance -= bet

        row = spin_row()
        print("Spinnningg ...\n")
        print_row(row)

        payout = get_payout(row, bet)
        if payout > 0:
            print(f"You Won {payout}")

        else:
            print("sorry you lost this round")

        balance += payout

        play_again = input("do you want to play again : Y/N").upper()
        if play_again != 'Y':
            break


if __name__ == '__main__':
    main()
