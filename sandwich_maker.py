class SandwichMaker:
    def __init__(self, resources):
        self.resources = resources

    def check_resources(self, ingredients):
        """Check if resources are enough for the sandwich."""
        for item in ingredients:
            if ingredients[item] > self.resources.get(item, 0):
                print(f"Sorry, there is not enough {item}.")
                return False
        return True

    def make_sandwich(self, size, ingredients):
        """Deduct the required ingredients from resources."""
        for item in ingredients:
            self.resources[item] -= ingredients[item]
        print(f"{size.title()} ham sandwich is ready! Enjoy!")

    def report(self):
        """Print the current resource levels."""
        print("\n--- Current Resources ---")
        for item, amount in self.resources.items():
            print(f"{item.capitalize()}: {amount}")
