# Practice Work: Username-Password Dictionary

# Empty dictionary to store usernames and passwords
users = {}

while True:
    print("===== Menu =====")
    print("1. Insert")
    print("2. Display all names")
    print("3. Display all passwords")
    print("4. Get password")
    print("5. Delete")
    print("6. Change password")

    choice = int(input("Enter your choice (1–6): "))

    if choice == 1:
        # Insert new username and password
        name = input("Enter username: ")
        password = input("Enter password: ")
        users[name] = password
        print(f"User '{name}' has been added.")

    elif choice == 2:
        # Display all names
        if users:
            print("Usernames:")
            for name in users.keys():
                print(name)
        else:
            print("No users found.")

    elif choice == 3:
        # Display all passwords
        if users:
            print("Passwords:")
            for password in users.values():
                print(password)
        else:
            print("No passwords found.")

    elif choice == 4:
        # Get password by username
        name = input("Enter username to get password: ")
        if name in users:
            print(f"Password for '{name}' is: {users[name]}")
        else:
            print("User not found.")

    elif choice == 5:
        # Delete a user
        name = input("Enter username to delete: ")
        if name in users:
            users.pop(name)
            print(f"User '{name}' has been deleted.")
        else:
            print("User not found.")

    elif choice == 6:
        # Change password
        name = input("Enter username to change password: ")
        if name in users:
            new_password = input("Enter new password: ")
            users[name] = new_password
            print(f"Password for '{name}' has been changed.")
        else:
            print("User not found.")

    else:
        print("Invalid choice! Please enter a number between 1 and 6.")