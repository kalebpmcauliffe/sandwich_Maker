class Cashier:
    def process_coins(self):
        """Prompts the user to insert coins and returns the total."""
        print("Please insert coins.")
        total = int(input("How many quarters?: ")) * 0.25
        total += int(input("How many dimes?: ")) * 0.10
        total += int(input("How many nickels?: ")) * 0.05
        total += int(input("How many pennies?: ")) * 0.01
        return round(total, 2)

    def transaction_result(self, money_received, item_cost):
        """Return True if payment is accepted, False otherwise."""
        if money_received >= item_cost:
            change = round(money_received - item_cost, 2)
            if change > 0:
                print(f"Here is ${change} in change.")
            print("Payment accepted.")
            return True
        else:
            print("Sorry, not enough money. Money refunded.")
            return False
