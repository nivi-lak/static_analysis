"""
Lab 5: Inventory System
A simple JSON-based inventory management system that has been
fully linted to pass Pylint, Bandit, and Flake8.
"""

import json
from datetime import datetime

# Global variable
# W0603: We will remove the global variable from here.
# stock_data = {}

def add_item(stock_data, item="default", qty=0, logs=None):
    """
    Adds an item to the global stock_data dictionary.
    Handles type errors for quantity.
    """
    if logs is None:
        logs = []

    if not item:
        return

    try:
        stock_data[item] = stock_data.get(item, 0) + qty
        logs.append(f"{str(datetime.now())}: Added {qty} of {item}")
    except TypeError:
        print(f"Error: Invalid quantity '{qty}' for item '{item}'. Must be a number.")


def remove_item(stock_data, item, qty):
    """
    Removes a given quantity of an item from the stock.
    Deletes the item if quantity drops to 0 or below.
    """
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
    except KeyError:
        print(f"Error: Item '{item}' not found, cannot remove.")
    except TypeError:
        print(f"Error: Invalid quantity '{qty}' for item '{item}'. Must be a number.")


def get_qty(stock_data, item):
    """Safely gets the quantity of an item, returning 0 if not found."""
    return stock_data.get(item, 0)

def load_data(file="inventory.json"):
    """
    Loads the inventory from a JSON file using a 'with open' block.
    Returns the loaded data.
    """
    try:
        # Use 'with open' for safe file handling
        with open(file, "r", encoding="utf-8") as f:
            data = json.loads(f.read())
            return data
    except FileNotFoundError:
        print(f"Warning: {file} not found. Starting with empty inventory.")
        return {}
    except json.JSONDecodeError:
        print(f"Error reading {file}. File may be corrupt. Starting empty.")
        return {}

def save_data(stock_data, file="inventory.json"):
    """Saves the current inventory to a JSON file."""
    try:
        # Use 'with open' for safe file handling
        with open(file, "w", encoding="utf-8") as f:
            f.write(json.dumps(stock_data, indent=4))
    except IOError as e:
        print(f"Error saving data to {file}: {e}")

def print_data(stock_data):
    """Prints a report of all items and their quantities."""
    print("\n--- Items Report ---")
    if not stock_data:
        print("Inventory is empty.")
    for item, quantity in stock_data.items():
        print(f"{item} -> {quantity}")
    print("--------------------")

def check_low_items(stock_data, threshold=5):
    """Returns a list of items with quantity below the threshold."""
    result = []
    for i, qty in stock_data.items():
        if qty < threshold:
            result.append(i)
    return result

def main():
    """Main function to run the inventory operations."""
    # W0603 Fix: 'global stock_data' is removed.
    # stock_data is now a local variable in main().
    stock_data = load_data()

    # Pass stock_data as an argument to all functions that need it.
    add_item(stock_data, "apple", 10)
    add_item(stock_data, "banana", -2)
    add_item(stock_data, 123, "ten")  # invalid type
    remove_item(stock_data, "apple", 3)
    remove_item(stock_data, "orange", 1)
    print(f"Apple stock: {get_qty(stock_data, 'apple')}")
    print(f"Low items: {check_low_items(stock_data)}")
    save_data(stock_data)
    print_data(stock_data)
    # eval("print('eval used')")  # dangerous

if __name__ == "__main__":
    main()
