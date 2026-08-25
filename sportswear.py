# =========================================
# SPORTSWEAR INVENTORY - SIMPLE CRUD PROGRAM
# =========================================
# This program lets you Create, Read, Update, and Delete
# sportswear products using a list of dictionaries.

import os

# ---- Starting data (list of dictionaries) ----
sportswear = [
    {"id": "S001", "name": "Running Shirt", "category": "Shirt", "price": 799, "stock": 25},
    {"id": "S002", "name": "Basketball Shorts", "category": "Shorts", "price": 899, "stock": 15},
    {"id": "S003", "name": "Training Shoes", "category": "Shoes", "price": 1999, "stock": 10}
]

# ---- A tuple of allowed categories ----
# Tuples are used here because this list of categories
# should NOT change while the program is running.
CATEGORIES = ("Shirt", "Shorts", "Shoes", "Jacket", "Socks", "Cap")

WIDTH = 44  # used to size the ASCII menu boxes

# ---- Column widths for the table view (like a database table) ----
COL_ID = 6
COL_NAME = 20
COL_CATEGORY = 12
COL_PRICE = 12
COL_STOCK = 9


# ---------------- ASCII UI HELPERS ----------------
def clear_screen():
    # "cls" clears the screen on Windows, "clear" does it on Mac/Linux.
    os.system("cls" if os.name == "nt" else "clear")


def pause_then_clear():
    # Gives the user a chance to read the output before the
    # screen gets wiped clean and the menu shows again.
    input("\nPress Enter to continue...")
    clear_screen()


def print_box_line():
    print("+" + "-" * (WIDTH - 2) + "+")


def print_box_text(text, center=False):
    if center:
        text = text.center(WIDTH - 4)
    else:
        text = text.ljust(WIDTH - 4)
    print("| " + text + " |")


def print_header(title):
    print()
    print_box_line()
    print_box_text(title, center=True)
    print_box_line()


def print_logo():
    print(r" ___  ____  _____  ____  ____  ___  _    _  ____    __    ____ ")
    print(r"/ __)(  _ \(  _  )(  _ \(_  _)/ __)( \/\/ )( ___)  /__\  (  _ \\")
    print(r"\__ \ )___/ )(_)(  )   /  )(  \__ \ )    (  )__)  /(__)\  )   /")
    print(r"(___/(__)  (_____)(_)\_) (__) (___/(__/\__)(____)(__)(__)(_)\_)")
    print("INVENTORY SYSTEM".center(WIDTH))


# ---------------- MENU ----------------
def print_menu():
    print_header("MAIN MENU")
    print_box_text("  1. Create Sportswear")
    print_box_text("  2. Read Sportswear")
    print_box_text("  3. Update Sportswear")
    print_box_text("  4. Delete Sportswear")
    print_box_text("  5. Exit")
    print_box_line()


# ---------------- TABLE HELPERS (database-style output) ----------------
def print_table_border():
    print("+" + "-" * COL_ID + "+" + "-" * COL_NAME + "+"
          + "-" * COL_CATEGORY + "+" + "-" * COL_PRICE + "+"
          + "-" * COL_STOCK + "+")


def print_table_header():
    print_table_border()
    row = ("|" + "ID".center(COL_ID)
           + "|" + "NAME".center(COL_NAME)
           + "|" + "CATEGORY".center(COL_CATEGORY)
           + "|" + "PRICE".center(COL_PRICE)
           + "|" + "STOCK".center(COL_STOCK) + "|")
    print(row)
    print_table_border()


def format_price(price):
    # Shows whole numbers without a decimal (799 instead of 799.0),
    # but keeps two decimals when the price actually has cents.
    if price == int(price):
        return "PHP " + str(int(price))
    return "PHP " + str(round(price, 2))


def print_table_row(item):
    price_text = format_price(item["price"])
    stock_text = str(item.get("stock", 0))
    row = ("|" + str(item["id"]).ljust(COL_ID)
           + "|" + str(item["name"])[:COL_NAME - 1].ljust(COL_NAME)
           + "|" + str(item["category"])[:COL_CATEGORY - 1].ljust(COL_CATEGORY)
           + "|" + price_text.rjust(COL_PRICE - 2) + "  "
           + "|" + stock_text.center(COL_STOCK) + "|")
    print(row)


def print_table(items):
    print_table_header()
    for item in items:
        print_table_row(item)
    print_table_border()


# ---------------- HELPER FUNCTIONS ----------------
def find_item(item_id):
    # Loops through the list and returns the matching item
    # or None if it is not found.
    for item in sportswear:
        if item["id"] == item_id:
            return item
    return None


def show_categories():
    print("Available categories:", ", ".join(CATEGORIES))


def get_price(prompt):
    # Keeps asking until the user types a valid positive number,
    # or "Q" to cancel and go back to the menu.
    while True:
        price_input = input(prompt).strip()
        if price_input.upper() == "Q":
            return None
        try:
            price = float(price_input)
            if price < 0:
                print("Price cannot be negative. Try again.")
                continue
            return price
        except ValueError:
            print("Invalid price. Please enter numbers only (e.g. 799 or 799.50).")


def get_stock(prompt):
    # Keeps asking until the user types a valid whole number (0 or more),
    # or "Q" to cancel and go back to the menu.
    while True:
        stock_input = input(prompt).strip()
        if stock_input.upper() == "Q":
            return None
        try:
            stock = int(stock_input)
            if stock < 0:
                print("Stock cannot be negative. Try again.")
                continue
            return stock
        except ValueError:
            print("Invalid stock. Please enter a whole number (e.g. 10, 25).")


def show_id_list():
    # Shows a small table of ID + name so the user
    # knows what IDs are available to choose from.
    print("\nAvailable products:")
    print_table(sportswear)


# ---------------- CRUD FUNCTIONS ----------------
def create_item():
    print_header("CREATE PRODUCT")
    print("(Type Q anytime to cancel and return to the menu)\n")

    item_id = input("Enter ID: ").strip().upper()
    if item_id == "Q":
        print("Cancelled.")
        return

    if find_item(item_id) is not None:
        print("ID already exists! Product was not added.")
        return

    name = input("Enter sportswear name: ").strip()
    if name.upper() == "Q":
        print("Cancelled.")
        return
    name = name.title()

    show_categories()
    category = input("Enter category: ").strip()
    if category.upper() == "Q":
        print("Cancelled.")
        return
    category = category.title()
    if category not in CATEGORIES:
        print("Note: that category is not in the list, but adding it anyway.")

    price = get_price("Enter price: ")
    if price is None:
        print("Cancelled.")
        return

    stock = get_stock("Enter stock quantity: ")
    if stock is None:
        print("Cancelled.")
        return

    new_item = {
        "id": item_id,
        "name": name,
        "category": category,
        "price": price,
        "stock": stock
    }
    sportswear.append(new_item)
    print("\nSportswear successfully added!")
    print_table([new_item])


def read_items():
    print_header("SPORTSWEAR LIST")
    if len(sportswear) == 0:
        print("No sportswear available.")
        return

    print_table(sportswear)
    print("Total products:", len(sportswear))


def update_item():
    print_header("UPDATE PRODUCT")

    if len(sportswear) == 0:
        print("No sportswear available to update.")
        return

    show_id_list()
    item_id = input("\nEnter the ID to update (or Q to cancel): ").strip().upper()
    if item_id == "Q":
        print("Cancelled.")
        return

    item = find_item(item_id)
    if item is None:
        print("Product not found.")
        return

    print("\nCurrent details:")
    print_table([item])
    print("Leave a field blank to keep the current value. (Q cancels)")

    new_id = input("New ID: ").strip().upper()
    if new_id == "Q":
        print("Cancelled. No changes were saved.")
        return
    if new_id != "":
        # Make sure no OTHER product is already using this ID.
        other_item = find_item(new_id)
        if other_item is not None and other_item is not item:
            print("That ID is already used by another product. ID was not changed.")
        else:
            item["id"] = new_id

    new_name = input("New name: ").strip()
    if new_name.upper() == "Q":
        print("Cancelled. No changes were saved.")
        return
    if new_name != "":
        item["name"] = new_name.title()

    show_categories()
    new_category = input("New category: ").strip()
    if new_category.upper() == "Q":
        print("Cancelled. No changes were saved.")
        return
    if new_category != "":
        item["category"] = new_category.title()

    new_price = input("New price: ").strip()
    if new_price.upper() == "Q":
        print("Cancelled. No changes were saved.")
        return
    if new_price != "":
        try:
            price = float(new_price)
            if price < 0:
                print("Price cannot be negative. Price was not changed.")
            else:
                item["price"] = price
        except ValueError:
            print("Invalid price. Price was not changed.")

    new_stock = input("New stock quantity: ").strip()
    if new_stock.upper() == "Q":
        print("Cancelled. No changes were saved.")
        return
    if new_stock != "":
        try:
            stock = int(new_stock)
            if stock < 0:
                print("Stock cannot be negative. Stock was not changed.")
            else:
                item["stock"] = stock
        except ValueError:
            print("Invalid stock. Stock was not changed.")

    print("\nSportswear successfully updated!")
    print_table([item])


def delete_item():
    print_header("DELETE PRODUCT")

    if len(sportswear) == 0:
        print("No sportswear available to delete.")
        return

    show_id_list()
    item_id = input("\nEnter the ID to delete (or Q to cancel): ").strip().upper()
    if item_id == "Q":
        print("Cancelled.")
        return

    item = find_item(item_id)
    if item is None:
        print("Product not found.")
        return

    print("\nYou are about to delete:")
    print_table([item])
    confirm = input("Are you sure? (y/n): ").strip().lower()

    if confirm == "y":
        sportswear.remove(item)
        print("Sportswear successfully deleted!")
    else:
        print("Delete cancelled.")


# ---------------- MAIN PROGRAM LOOP ----------------
def main():
    clear_screen()
    print_logo()

    # These are all the ways a user can choose to exit,
    # in case they type something other than "5".
    exit_words = ("5", "q", "quit", "exit")

    while True:
        print_menu()
        choice = input("Choose a number (1-5, or Q to quit): ").strip().lower()

        if choice == "1":
            create_item()
            pause_then_clear()
        elif choice == "2":
            read_items()
            pause_then_clear()
        elif choice == "3":
            update_item()
            pause_then_clear()
        elif choice == "4":
            delete_item()
            pause_then_clear()
        elif choice in exit_words:
            print_header("GOODBYE")
            print_box_text("Thank you for using")
            print_box_text("Sportswear Inventory!", center=True)
            print_box_line()
            break
        else:
            print("\nInvalid choice.")
            print("Please enter a number from 1 to 5, or type Q to quit.")
            pause_then_clear()


# Run the program
main()