from auth import verify_master_password
from storage import save_password, load_passwords

print("🔐 Welcome to Secure Password Manager")

master = input("Enter Master Password: ")

if not verify_master_password(master):
    print("❌ Wrong password. Exiting.")
    exit()

while True:
    print("""
1. Add New Password
2. View All Passwords
3. Search Password
4. Exit
""")

    choice = input("Choose: ")

    if choice == "1":
        app = input("App Name: ")
        user = input("Username: ")
        pwd = input("Password: ")
        save_password(app, user, pwd)
        print("✅ Saved Successfully")

    elif choice == "2":
        passwords = load_passwords()
        for app, user, pwd in passwords:
            print(f"{app} | {user} | {pwd}")

    elif choice == "3":
        search = input("Search App: ")
        found = False
        for app, user, pwd in load_passwords():
            if search.lower() in app.lower():
                print(f"{app} | {user} | {pwd}")
                found = True
        if not found:
            print("❌ Not Found")

    elif choice == "4":
        print("🔒 Vault locked.")
        break

    else:
        print("❌ Invalid choice")
