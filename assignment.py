# davies_contacts_program.py

filename = "davies_contacts.txt"

try:
    # Writing content to file (overwrite mode)
    with open(filename, "w") as file:
        file.write("Lilian,Grace,Issah\n")

    # Reading content from file
    with open(filename, "r") as file:
        content = file.read()
        print("📖 File Content after writing:")
        print(content)

    # Ask user for new names to append
    new_contacts = input("Enter names to add (comma-separated): ")

    # Appending content to file
    with open(filename, "a") as file:
        file.write(new_contacts + "\n")

    # Reading again to confirm append worked
    with open(filename, "r") as file:
        updated_content = file.read()
        print("\n📖 File Content after appending:")
        print(updated_content)

except FileNotFoundError:
    print("❌ Error: The file was not found.")
except PermissionError:
    print("❌ Error: You don’t have permission to access this file.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")

