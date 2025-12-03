import os

# =============================
# Class: LibraryItem
# =============================
class LibraryItem:
    def __init__(self, item_id, title, item_type, daily_late_fee):
        self.item_id = item_id
        self.title = title
        self.item_type = item_type
        self.daily_late_fee = float(daily_late_fee)

    def __str__(self):
        return f"{self.item_id} - {self.title} ({self.item_type}) Late Fee: ${self.daily_late_fee:.2f}/day"


# =============================
# Class: CheckoutItem
# =============================
class CheckoutItem:
    def __init__(self, library_item, loan_days):
        self.library_item = library_item
        self.loan_days = loan_days  # Books can be loaned for 7 days, DVDs can be loaned for 3 :D

    def late_fee(self, days_late):
        if days_late <= 0:
            return 0
        return days_late * self.library_item.daily_late_fee

    def __str__(self):
        return f"{self.library_item.item_id} - {self.library_item.title} ({self.loan_days} days allowed)"


# =============================
# Library System
# =============================
class LibrarySystem:
    def __init__(self):
        self.catalog = []
        self.checkouts = []
        self.load_catalog()

    # Load (or create) catalog file
    def load_catalog(self, filename="catalog.txt"):
       
        self.catalog = []

        if not os.path.exists(filename):
            print("catalog.txt not found — creating default catalog...")

            default_items = [
                "1,The Hobbit,Book,0.50\n",
                "2,Wall-E,DVD,1.00\n",
                "3,Turtles all the way down,Book,0.50\n"
            ]

            with open(filename, "w") as f:
                f.writelines(default_items)

        # Load catalog items
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    self.catalog.append(LibraryItem(parts[0], parts[1], parts[2], parts[3]))

        print("Catalog loaded.")

 

    # Add item to catalog
    def add_item(self):
        while True:
            item_id = input("ID: "  ).strip()
            if any(item.item_id == item_id for item in self.catalog):
                print("This ID already exists! Please check the current items and change it.")
            else:
                break
        title = input("Title: ")
        while True:
            item_type = input("Type (Book/DVD): ").strip()
            if item_type.lower() in ["book","dvd"]:
                item_type = item_type.capitalize()
                break
            else:
                print("Please either input 'DVD' or 'Book'!")

        while True:
            fee_input = input("Late fee per day: ").strip()
            try:
                fee = float(fee_input)
                if fee < 0:
                    print("Fee cannot be negative!")
                else:
                    break
            except ValueError:  
                print("Please enter a valid number!")

        item = LibraryItem(item_id, title, item_type, fee)
        self.catalog.append(item)

        with open("catalog.txt", "a") as f:
            f.write(f"{item_id},{title},{item_type},{fee}\n")

        print("Item added.")


    # View items
    def view_items(self):
        print("\n--- Available Items ---")
        for item in self.catalog:
            print(item)


    # Check out item
    def check_out(self):
        item_id = input("Enter item ID: ")

        for item in self.catalog:
            if item.item_id == item_id:
                loan_days = 3 if item.item_type.lower() == "dvd" else 7
                self.checkouts.append(CheckoutItem(item, loan_days))
                print(f"Checked out {item.title} ({loan_days} days allowed).")
                return

        print("Item not found.")


    # Return item
    def return_item(self):
        item_id = input("Enter ID to return: ")

        for checkout in self.checkouts:
            if checkout.library_item.item_id == item_id:
                self.checkouts.remove(checkout)
                print("Item returned.")
                return

        print("Item not found.")


    # Save checkout list
    def save_checkouts(self, filename="myCheckouts.txt"):
        with open(filename, "w") as f:
            for item in self.checkouts:
                f.write(f"{item.library_item.item_id},{item.library_item.title},{item.library_item.item_type},{item.loan_days}\n")
        print("Checkout list saved.")

    # Load checkout list
    def load_checkouts(self, filename="myCheckouts.txt"):
        if not os.path.exists(filename):
            print("No saved checkout list found.")
            return

        self.checkouts = []

        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    item_id, title, item_type, loan_days = parts
                    for catalog_item in self.catalog:
                        if catalog_item.item_id == item_id:
                            self.checkouts.append(CheckoutItem(catalog_item, int(loan_days)))
                            break

        print("Checkout list loaded.")

    # Receipt
    def show_receipt(self):
        if not self.checkouts:
            print("No items checked out.")
            return

        days_late = int(input("Enter days late (0 if on time): "))

        print("\n--- Checkout Receipt ---")
        total = 0

        for item in self.checkouts:
            fee = item.late_fee(days_late)
            print(f"{item.library_item.title} - ${fee:.2f}")
            total += fee

        print(f"Total Late Fees: ${total:.2f}")
        print("----------------------\n")


# =============================
# Menu Loop
# =============================
def menu():
    system = LibrarySystem()

    while True:
        print("\nLibrary Menu:")
        print("1. Add Item")
        print("2. View Items")
        print("3. Check Out")
        print("4. Return Item")
        print("5. View Receipt")
        print("6. Save Checkout List")
        print("7. Load Checkout List")
        print("8. Exit")

        choice = input("> ")

        if choice == "1":
            system.add_item()
        elif choice == "2":
            system.view_items()
        elif choice == "3":
            system.check_out()
        elif choice == "4":
            system.return_item()
        elif choice == "5":
            system.show_receipt()
        elif choice == "6":
            system.save_checkouts()
        elif choice == "7":
            system.load_checkouts()
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

menu()
