import json
import os

CONTACT_FILE = "contacts_data.json"

def load_contacts():
    if os.path.exists(CONTACT_FILE):
        try:
            with open(CONTACT_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return {}
    return {}

def save_contacts(all_contacts):
    with open(CONTACT_FILE, "w") as file:
        json.dump(all_contacts, file, indent=4)

def show_menu():
    print("\n===== Contact Book =====")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    print("========================")

def add_contact(all_contacts):
    print("\n--- Add New Contact ---")
    name = input("Name: ").strip()

    if name in all_contacts:
        print("This contact already exists.")
        return

    phone = input("Phone Number: ").strip()
    email = input("Email: ").strip()
    address = input("Address: ").strip()

    all_contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address
    }

    save_contacts(all_contacts)
    print(f"\nContact '{name}' has been added.")

def view_contacts(all_contacts):
    print("\n--- Contact List ---")

    if not all_contacts:
        print("No contacts available.")
        return

    for name, info in all_contacts.items():
        print(f"{name} - {info['phone']}")

def search_contact(all_contacts):
    print("\n--- Search Contact ---")

    if not all_contacts:
        print("Your contact book is empty.")
        return

    query = input("Enter name or phone number: ").strip()
    matches = []

    for name, info in all_contacts.items():
        if query.lower() in name.lower() or query in info["phone"]:
            matches.append((name, info))

    if not matches:
        print("No matching contact found.")
        return

    print(f"\nFound {len(matches)} result(s):")
    for name, info in matches:
        print(f"\nName: {name}")
        print(f"Phone: {info['phone']}")
        print(f"Email: {info['email']}")
        print(f"Address: {info['address']}")

def update_contact(all_contacts):
    print("\n--- Update Contact ---")
    name = input("Enter contact name to update: ").strip()

    if name not in all_contacts:
        print("Contact not found.")
        return

    current = all_contacts[name]

    print("Press Enter to keep old value.")
    new_phone = input(f"New Phone ({current['phone']}): ").strip()
    new_email = input(f"New Email ({current['email']}): ").strip()
    new_address = input(f"New Address ({current['address']}): ").strip()

    if new_phone:
        current["phone"] = new_phone
    if new_email:
        current["email"] = new_email
    if new_address:
        current["address"] = new_address

    save_contacts(all_contacts)
    print("Contact updated successfully.")

def delete_contact(all_contacts):
    print("\n--- Delete Contact ---")
    name = input("Enter contact name to delete: ").strip()

    if name not in all_contacts:
        print("Contact not found.")
        return

    confirm = input(f"Are you sure you want to delete '{name}'? (y/n): ").lower()

    if confirm == "y":
        del all_contacts[name]
        save_contacts(all_contacts)
        print("Contact deleted.")
    else:
        print("Deletion cancelled.")

def main():
    contacts = load_contacts()

    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("\nThank you for visiting Contact Book.")
            break
        else:
            print("Invalid choice. Please choose between 1-6.")

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
