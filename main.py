# main.py

from data import recipes, resources
from sandwich_maker import SandwichMaker
from cashier import Cashier

def main():
    sandwich_maker = SandwichMaker(resources)
    cashier = Cashier()

    while True:
        choice = input("What would you like? (small/medium/large/report/off): ").strip().lower()

        if choice == "off":
            print("Turning off the sandwich machine. Goodbye!")
            break

        elif choice == "report":
            sandwich_maker.report()
            continue

        elif choice in recipes:  # small / medium / large
            sandwich = recipes[choice]
            ingredients = sandwich["ingredients"]
            cost = sandwich["cost"]

            # 1) Check ingredients
            if not sandwich_maker.check_resources(ingredients):
                # check_resources should print what's missing
                continue

            # 2) Collect coins
            print(f"The {choice} sandwich costs ${cost:.2f}.")
            money_received = cashier.process_coins()

            # 3) Process transaction
            if cashier.transaction_result(money_received, cost):
                # 4) Make sandwich and deduct ingredients
                sandwich_maker.make_sandwich(choice, ingredients)
            else:
                # Not enough money; transaction_result already printed refund message
                pass

        else:
            print("Invalid option. Please choose 'small', 'medium', 'large', 'report', or 'off'.")

if __name__ == "__main__":
    main()
