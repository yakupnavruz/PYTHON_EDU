def number_Add(name, number, phonebook):
    if name in phonebook:
        print(f"{name} is already in the phonebook.")
    else:
        phonebook[name] = number
        print(f"Added {name} with number {number} to the phonebook.")


def number_Delete(name, phonebook):
    if name in phonebook:
        del phonebook[name]
        print(f"Deleted {name} from the phonebook.")
    else:
        print(f"{name} not found in the phonebook.")


def number_Search(name, phonebook):
    if name in phonebook:
        print(f"{name}'s number is {phonebook[name]}.")
    else:
        print(f"{name} not found in the phonebook.")


def display_Phonebook(phonebook):
    if phonebook:
        for name, number in phonebook.items():
            print(f"{name}: {number}")
    else:
        print("The phonebook is empty.")


def main():
    phonebook = {}
    while True:
        print("\nPhonebook Menu:")
        print("1. Add Number")
        print("2. Delete Number")
        print("3. Search Number")
        print("4. Display Phonebook")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ")
        
        if choice == '1':
            name = input("Enter name: ")
            number = input("Enter number: ")
            if number.isdigit():
                number_Add(name, number, phonebook)
            else:
                print("Invalid number. Please enter digits only.")
        elif choice == '2':
            name = input("Enter name to delete: ")
            number_Delete(name, phonebook)
        elif choice == '3':
            name = input("Enter name to search: ")
            number_Search(name, phonebook)
        elif choice == '4':
            display_Phonebook(phonebook)
        elif choice == '5':
            print("Exiting the phonebook.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
#------------------------------------------------------------------