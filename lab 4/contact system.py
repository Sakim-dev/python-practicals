
contacts = {}


phone_index = {}



def add_contact(name, phone, email, address):
    key = name.lower()                              
    if key in contacts:                            
        return f"Error: Contact '{name}' already exists"
    if phone in phone_index:                       
        return f"Error: Phone {phone} already belongs to '{phone_index[phone]}'"
    contacts[key] = {
        "name": name,                               
        "phone": phone,
        "email": email,
        "address": address
    }
    phone_index[phone] = name                      
    return f"Contact '{name}' added"


def search(name):
    key = name.lower()
    if key not in contacts:                        
        print(f"No contact named '{name}'")
        return
    c = contacts[key]
    print(f"\nName:    {c['name']}")
    print(f"Phone:   {c['phone']}")
    print(f"Email:   {c['email']}")
    print(f"Address: {c['address']}")


def search_by_phone(phone):
    if phone not in phone_index:
        print(f"No contact with phone {phone}")
        return
    search(phone_index[phone])                            


def search_partial(fragment):
    """Find all contacts whose name contains the fragment (case-insensitive)."""
    frag = fragment.lower()
    matches = [key for key in contacts if frag in key]
    if not matches:
        print(f"No contacts matching '{fragment}'")
        return
    print(f"\nMatches for '{fragment}':")
    for key in sorted(matches):
        c = contacts[key]
        print(f"  {c['name']:<20} {c['phone']:<15} {c['email']}")



def update_contact(name, field, value):
    key = name.lower()
    if key not in contacts:
        return f"Error: No contact named '{name}'"
    valid_fields = {"phone", "email", "address", "name"}
    if field not in valid_fields:
        return f"Error: Invalid field '{field}'. Choose from {valid_fields}"

    contact = contacts[key]


    if field == "phone":
        if value in phone_index and phone_index[value] != contact["name"]:
            return f"Error: Phone {value} already belongs to '{phone_index[value]}'"
        phone_index.pop(contact["phone"], None)     # remove old mapping
        phone_index[value] = contact["name"]        # add new mapping
        contact["phone"] = value
        return f"Updated phone for '{contact['name']}'"


    if field == "name":
        new_key = value.lower()
        if new_key in contacts:
            return f"Error: Contact '{value}' already exists"
        contact["name"] = value
        contacts[new_key] = contacts.pop(key)       # move to new key
        return f"Renamed '{name}' to '{value}'"


    contact[field] = value
    return f"Updated {field} for '{contact['name']}'"



def delete_contact(name):
    key = name.lower()
    if key not in contacts:
        return f"Error: No contact named '{name}'"
    c = contacts.pop(key)                           # remove and capture
    phone_index.pop(c["phone"], None)               # keep index in sync
    return f"Deleted contact '{c['name']}'"



def display_all():
    if not contacts:
        print("No contacts stored.")
        return
    print(f"\n{'Name':<20} {'Phone':<15} {'Email':<28} {'Address'}")
    print("-" * 85)
    for c in sorted(contacts.values(), key=lambda x: x["name"].lower()):
        print(f"{c['name']:<20} {c['phone']:<15} {c['email']:<28} {c['address']}")



def menu():
    
    add_contact("Samuel", "0710211282", "samuel@example.com", "Nakuru")
    add_contact("sarah", "0733000000", "sarah@example.com", "Nairobi")

    while True:
        print("\n=== Contact Management System ===")
        print("1. Add contact       2. Search by name")
        print("3. Search by phone   4. Partial search")
        print("5. Update contact    6. Delete contact")
        print("7. Display all       0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            email = input("Email: ").strip()
            addr = input("Address: ").strip()
            print(add_contact(name, phone, email, addr))

        elif choice == "2":
            search(input("Name: ").strip())

        elif choice == "3":
            search_by_phone(input("Phone: ").strip())

        elif choice == "4":
            search_partial(input("Name fragment: ").strip())

        elif choice == "5":
            name = input("Name: ").strip()
            field = input("Field (phone/email/address/name): ").strip().lower()
            value = input(f"New {field}: ").strip()
            print(update_contact(name, field, value))

        elif choice == "6":
            print(delete_contact(input("Name: ").strip()))

        elif choice == "7":
            display_all()

        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()