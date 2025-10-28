import json

# File to store our contacts
FILENAME = 'contacts.json'

def load_contacts():
    """Load contacts from JSON file or return empty list if file doesn't exist."""
    try:
        with open(FILENAME, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []  # Return empty list if file doesn't exist yet
    except json.JSONDecodeError:
        print("Warning: Contacts file is corrupted. Starting with empty list.")
        return []  # Return empty list if file is corrupted
    except IOError as e:
        print(f"Error loading file: {e}")
        return []

def save_contacts(contacts):
    """Save contacts list to JSON file."""
    try:
        with open(FILENAME, 'w') as file:
            json.dump(contacts, file, indent=4)
        print("Contacts saved successfully!")
    except IOError as e:
        print(f"Error saving file: {e}")

def add_contact():
    """Add a new contact to the list."""
    name = input("Enter contact name: ")
    phone = input("Enter contact phone: ")
    email = input("Enter contact email (optional, press enter to skip): ")
    
    # Create the contact as a dictionary
    contact = {'name': name, 'phone': phone}
    
    # Only add email if user entered one
    if email:
        contact['email'] = email
        
    # Load existing contacts
    contacts = load_contacts()
    
    # Add the new contact
    contacts.append(contact)
    
    # Save the updated list
    save_contacts(contacts)

def display_contacts():
    """Display all contacts in a nicely formatted way."""
    contacts = load_contacts()
    
    if not contacts:
        print("No contacts found.")
        return
        
    print("\n==== Your Contacts ====")
    for i, contact in enumerate(contacts, 1):
        print(f"\n{i}. {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        if 'email' in contact:
            print(f"   Email: {contact['email']}")
    print("\n======================")

def main():
    """Run the contact manager program."""
    print("Welcome to Contact Manager!")
    
    while True:
        print("\nOptions:")
        print("1. Add a contact")
        print("2. Display all contacts")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ")
        
        if choice == '1':
            add_contact()
        elif choice == '2':
            display_contacts()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

# Run the program if this script is executed directly
if __name__ == "__main__":
    main()