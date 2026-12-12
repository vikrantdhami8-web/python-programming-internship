"""Week 3 - Objective 2: Simple Phone Book using a dictionary and functions."""


def add_contact(phone_book: dict[str, str]) -> None:
    """Add a new contact to the phone book."""
    name = input("Enter contact name: ").strip()
    if not name:
        print("Contact name cannot be empty.")
        return
    if name in phone_book:
        print(f"'{name}' already exists with number {phone_book[name]}.")
        return
    number = input("Enter phone number: ").strip()
    if not number:
        print("Phone number cannot be empty.")
        return
    phone_book[name] = number
    print(f"Contact '{name}' added successfully.")


def search_contact(phone_book: dict[str, str]) -> None:
    """Search for a contact by name (case-insensitive fallback)."""
    name = input("Enter contact name to search: ").strip()
    if name in phone_book:
        print(f"Found: {name} -> {phone_book[name]}")
        return
    matches = [k for k in phone_book if k.lower() == name.lower()]
    if matches:
        matched_name = matches[0]
        print(f"Found: {matched_name} -> {phone_book[matched_name]}")
    else:
        print(f"Contact '{name}' not found.")


def update_contact(phone_book: dict[str, str]) -> None:
    """Update an existing contact's phone number."""
    name = input("Enter contact name to update: ").strip()
    if name not in phone_book:
        print(f"Contact '{name}' does not exist.")
        return
    new_number = input(f"Enter new phone number for '{name}': ").strip()
    if not new_number:
        print("Phone number cannot be empty.")
        return
    phone_book[name] = new_number
    print(f"Contact '{name}' updated to {new_number}.")


def delete_contact(phone_book: dict[str, str]) -> None:
    """Delete a contact from the phone book."""
    name = input("Enter contact name to delete: ").strip()
    if name in phone_book:
        removed = phone_book.pop(name)
        print(f"Deleted '{name}' ({removed}) from phone book.")
    else:
        print(f"Contact '{name}' not found.")


def display_contacts(phone_book: dict[str, str]) -> None:
    """Display all contacts sorted alphabetically."""
    if not phone_book:
        print("Phone book is empty.")
        return
    print("\n--- Saved Contacts ---")
    for name in sorted(phone_book):
        print(f"  {name:<18}: {phone_book[name]}")


def main() -> None:
    phone_book: dict[str, str] = {}
    while True:
        print("\n=== Phone Book Menu ===")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Number")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()
        if choice == "1":
            add_contact(phone_book)
        elif choice == "2":
            search_contact(phone_book)
        elif choice == "3":
            update_contact(phone_book)
        elif choice == "4":
            delete_contact(phone_book)
        elif choice == "5":
            display_contacts(phone_book)
        elif choice == "6" or choice.lower() == "exit":
            print("Exiting Phone Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please select an option from 1 to 6.")


if __name__ == "__main__":
    main()
