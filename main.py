contacts = {}

while True:
    print("---CONTACT BOOK MANAGEMENT SYSTEM---")
    print("1. Create Contact")
    print("2. View Contact")
    print("3. Update Contact")
    print("4. Deleted Contact")
    print("5. Search Contact")
    print("6. Count Contact")
    print("7. Exit")

    choice = input("Enter your Choice: ")

    if choice == '1':
        name = input("Enter name: ")
        if name in contacts:
            print(f"Contact name {name} already exists!")
        else:
            age = int(input("Enter age: "))
            number = int(input("Enter the Number: "))
            email = input("Enter the email: ")
            contacts[name] = {'Age' : age, 'Number' : number, 'Email' : email}
            print(f"Contact name {name} has been created successfully")

    elif choice == '2':
        name = input("Enter Contact name to view: ")
        if name in contacts:
            contact = contacts[name]
            print(f"Name : {name}| Age : {age}| Number : {number}| Email : {email}")
        else:
            print("Contact Not Found!")

    elif choice == '3':
        name = input("Enter the name you want to update: ")
        if name in contacts:
            age = int(input("Enter Update age: "))
            number = int(input("Enter the Update Number: "))
            email = input("Enter the Update email: ")
            contacts[name] = {'Age' : age, 'Number' : number, 'Email' : email}
        else:
            print("Contact Not Found!")

    elif choice == '4':
        name = input("Enter the name you want to delete: ")
        if name in contacts:
            del contacts[name]
            print(f"Contact name {name} has been deleted successfully")
        else:
            print("Contact Not Found!")


    elif choice == '5':
        search_name = input("Enter Contact name to search: ")
        found = False
        for name, contact in contacts.items():
            if search_name.lower() in name.lower():
                print(f"Found - Name: {name}, Age: {age}, Mobile Number: {number}, Email: {email}")
                found = True
        if not found:
            print("No Contact Found with that name")

    elif choice == '6':
        print(f"Total Contact in your book: {len(contacts)}")

    elif choice == '7':
        print("Good Bye .... Closing the Program......")
        break

    else:
        print("Invalid Input!")