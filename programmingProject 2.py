

class Beverage:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class VendingMachine:
    def __init__(self):
        self.inventory = {
            "1": Beverage("Classic Cola", 1.50),
            "2": Beverage("Orange Fizz", 1.25),
            "3": Beverage("Lemon Lime", 1.25),
            "4": Beverage("Root Beer", 1.50),
            "5": Beverage("Spring Water", 1.00),
            "6": Beverage("Peach Iced Tea", 1.75)
        }

    def display_menu(self):
        print("\n--- REFRESHMENT CENTER ---")
        for key, item in self.inventory.items():
            print(f"[{key}] {item.name:15} | ${item.price:.2f}")
        print("--------------------------")

    def process_transaction(self, choice):
        beverage = self.inventory[choice]
        print(f"You selected: {beverage.name}")
        print(f"Price: ${beverage.price:.2f}")

        inserted_money = 0.0
        while inserted_money < beverage.price:
            try:
                needed = beverage.price - inserted_money
                payment = float(input(f"Please insert money (Remaining: ${needed:.2f}): $"))
                if payment <= 0:
                    print("The machine doesn't accept zero dollars. Try again.")
                    continue
                inserted_money += payment
            except ValueError:
                print("Invalid input. The coin slot only takes numbers")

        change = inserted_money - beverage.price
        print(f"\n DROP")
        print(f"Vending {beverage.name}...")
        if change > 0:
            print(f"Don't forget your change: ${change:.2f}")
        print("Enjoy your drink!")

    def run(self):
        print("Vending Machine Initialized.")
        while True:
            self.display_menu()
            user_choice = input("Select an option (1-6) or 'q' to maintenance: ").strip()

            if user_choice.lower() == 'q':
                print("Maintenance mode requested... Just kidding.")
                continue

            if user_choice in self.inventory:
                self.process_transaction(user_choice)
            else:
                print("\n[!] Invalid selection. Please try again.")




# Instantiate and start the machine
if __name__ == "__main__":
    machine = VendingMachine()
    machine.run()