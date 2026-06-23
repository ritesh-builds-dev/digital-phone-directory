import re

class Contact:

    @classmethod
    def validate_phone_number(cls, phone_number):
        pattern = r'^\d{10}$'
        if re.match(pattern, phone_number):
            return True
        else:
            return False
        


if __name__ == "__main__":
    print("Welcome to the Phone Book Application!")



while True:

    print("\n--- PHONE BOOK MENU ---")
    print("1. Add Contact & Save")
    print("2. Show all Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Select option (1-5): ")

    if choice == "1":

        while True:

            name = input("Enter contact name: ")
            phone_number = input("Enter contact phone number: ")

            if Contact.validate_phone_number(phone_number):
                is_duplicate = False
                try:
                    with open ("contacts.txt", "r") as file:
                        for line in file:
                            if phone_number in line:
                                is_duplicate = True
                                break
                except FileNotFoundError:
                    pass
                
                if is_duplicate:
                    print(f"Error: This phone number is already saved!")
                else:
                    with open("contacts.txt", "a") as file:
                        file.write(f"Name: {name}, Phone Number: {phone_number}\n")

                more = input("Do you want to add another contact? (y/n): ")
                if more.lower() != 'y':
                    break

            else:
                print("Invalid phone number. Please enter a 10-digit number.")

     
    elif choice == "2":
        try:
            with open("contacts.txt", "r") as file:
                contacts = file.readlines()
                if contacts:
                    print("\nAll Contacts:")
                    for contact in contacts:
                        print(contact.strip())
                else:
                    print("No contacts found.")
        except FileNotFoundError:
            print("No contact file found.")


        
    elif choice == "3":

        while True:

            print("\n--- Search Your Contacts ---")
            print("1. Search by Name")
            print("2. Search by Phone Number")

            search_choice = input("Select option (1-2): ")
            
            if search_choice == "1":
                try:
                    with open("contacts.txt", "r") as file:
                        Found = False
                        search_name = input("Enter the name to search: ")

                        for contact in file:
                            if search_name.lower() in contact.lower():
                                print(f"Found: {contact.strip()}")
                                Found = True
                                break

                        if not Found:
                            print(f"No contact found for {search_name}.")
                except FileNotFoundError:
                    print("No contacts file found.")
                

            elif search_choice == "2":

                print("\n--- Search by Phone Number ---")
                search_number = input("Enter the phone number to search: ")
            
                if not Contact.validate_phone_number(search_number):
                    print("Invalid phone number. Please enter a 10-digit number.")

                else:
                    try:
                        with open("contacts.txt", "r") as file:
                            Found = False

                            for contact in file:
                                if search_number in contact:
                                    print(f"Found: {contact.strip()}")
                                    Found = True
                                    break

                            if not Found:
                                print(f"No contact found for {search_number}.")
                    except FileNotFoundError:
                        print("No contacts file found.")

            more = input("\nDo you want to search again? (y/n): ")
            if more.lower() != 'y':
                break

    elif choice == "4":

        while True:

            delete_name = input("Enter the name of the contact to delete: ")

            try:
                with open("contacts.txt", "r") as file:
                    lines = file.readlines()

                new_contacts = []
                found = False
                
                for line in lines:
                    name_part = line.split(",")[0].replace("Name: ", "").strip()
                    
                    if name_part.lower() != delete_name.lower():
                        new_contacts.append(line)
                    else:
                        found = True
                
                if found:

                    with open("contacts.txt", "w") as file:
                        file.writelines(new_contacts)
                    print(f"Contact '{delete_name}' deleted successfully.")

                else:
                    print(f"No contact found for {delete_name}.")

            except FileNotFoundError:
                print("No contacts file found to delete from.")

            more = input("Do you want to delete another contact? (y/n): ")
            if more.lower() != 'y':
                break

    elif choice == "5":
        print("Goodbye! 👋")
        break
    else:
        print("Invalid choice, try again.")
