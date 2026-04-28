import os

FILE_NAME = "shopping_list.txt"

def load_items():
    """Load items from file."""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        items = file.read().splitlines()
    return items

def save_items(items):
    """Save items to file."""
    with open(FILE_NAME, "w") as file:
        for item in items:
            file.write(item + "\n")

def view_items(items):
    """Display shopping list."""
    if not items:
        print("\nYour shopping list is empty.\n")
    else:
        print("\nShopping List:")
        for i, item in enumerate(items, start=1):
            print(f"{i}. {item}")
        print()

def add_item(items):
    """Add a new item."""
    item = input("Enter item to add: ").strip()
    if item:
        items.append(item)
        save_items(items)
        print(f"'{item}' added.\n")
    else:
        print("Invalid input.\n")

def remove_item(items):
    """Remove an item."""
    view_items(items)
    if not items:
        return
    
    try:
        index = int(input("Enter item number to remove: "))
        if 1 <= index <= len(items):
            removed = items.pop(index - 1)
            save_items(items)
            print(f"'{removed}' removed.\n")
        else:
            print("Invalid number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

def clear_items(items):
    """Clear all items."""
    confirm = input("Are you sure? (y/n): ").lower()
    if confirm == 'y':
        items.clear()
        save_items(items)
        print("Shopping list cleared.\n")

def main():
    items = load_items()

    while True:
        print("==== Shopping List Manager ====")
        print("1. View items")
        print("2. Add item")
        print("3. Remove item")
        print("4. Clear list")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            view_items(items)
        elif choice == "2":
            add_item(items)
        elif choice == "3":
            remove_item(items)
        elif choice == "4":
            clear_items(items)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()