#CODSOFT - Task 5.py
#CODSOFT - Task 5: Contact Book
#Created by Sanjana

contacts = {}

def show_menu():
    print("\n--- CONTACT BOOK ---")
    print("1. Add Contact")
    print("2. View All Contact")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    
while True:
    show_menu()
    choice = input("Choose option (1-6): ")
    
    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone: ")
        email = input("Enter Email: ")
        address = input("Enter Address: ")
        contacts[name] = {"phone": phone, "email": email, "address": address}
        print(f"Contact {name} added!")
        
    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts saved yet.")
        else:
            print("\nAll Contacts: ")
            for name, details in contacts.items():
                print(f"Name: {name}, Phone: {details['phone']}, Email: {details['email']}, Address: {details['address']}")
                found = True
            if not found:
                print("Contact not found!")
                
    elif choice == "4":
        name = input("Enter Name to update: ")
        if name in contacts:
            phone = input("Enter New Phone: ")
            email = input("Enter New Email: ")
            address = input("Enter New Address: ")
            contacts[name] = {"phone": phone, "email": email, "address": address}
            print("Contacts updated!")
        else:
            print("Contact not found!")
            
    elif choice == "5":
        name = input("Enter Name to delete: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted!")
        else:
            print("Contact not found!")
            
    elif choice == "6":
        print("Bye! Contact Book closed.")
        break
    else:
        print("Please choose option 1 to 6 only")