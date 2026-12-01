
"""
========================================================
Project 03: Password Vault
Part 1: Python Practical Projects (Projects 1-5)

Created by: Ghazal

Description:
A password manager that securely stores account information
using encryption. It supports adding, searching, editing,
deleting, generating, and checking passwords.

Requirements:
pip install cryptography
========================================================
"""

import json
import base64
import secrets
import string
import shutil

from pathlib import Path
from getpass import getpass
from datetime import datetime

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


# --------------------------------------------------------
# 1. Application Settings
# --------------------------------------------------------

VAULT_FILE = Path("vault.enc")
MAX_ATTEMPTS = 3
ITERATIONS = 600000


# --------------------------------------------------------
# 2. Generate an Encryption Key
# --------------------------------------------------------

def derive_key(password, salt):
    """
    Derive an encryption key from the master password.
    PBKDF2 makes password guessing more expensive.
    """

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS
    )

    key = kdf.derive(password.encode("utf-8"))

    return base64.urlsafe_b64encode(key)


# --------------------------------------------------------
# 3. Save Encrypted Vault Data
# --------------------------------------------------------

def save_vault(data, salt, fernet):
    """
    Convert account data to JSON, encrypt it,
    and save it to the vault file.
    """

    encrypted_data = fernet.encrypt(
        json.dumps(data, ensure_ascii=False).encode("utf-8")
    )

    vault_content = {
        "salt": base64.b64encode(salt).decode("utf-8"),
        "data": encrypted_data.decode("utf-8")
    }

    temporary_file = VAULT_FILE.with_suffix(".tmp")

    temporary_file.write_text(
        json.dumps(vault_content, indent=4),
        encoding="utf-8"
    )

    temporary_file.replace(VAULT_FILE)


# --------------------------------------------------------
# 4. Create a New Vault
# --------------------------------------------------------

def create_vault():
    """
    Create a new vault and ask the user to set
    a master password.
    """

    print("\n========== CREATE PASSWORD VAULT ==========")

    while True:

        master_password = getpass("Create master password: ")

        if len(master_password) < 12:
            print("Password must contain at least 12 characters.")
            continue

        confirmation = getpass("Confirm master password: ")

        if master_password != confirmation:
            print("Passwords do not match. Try again.")
            continue

        break

    salt = secrets.token_bytes(16)

    key = derive_key(master_password, salt)

    fernet = Fernet(key)

    data = {}

    save_vault(data, salt, fernet)

    print("\nVault created successfully!")

    return data, salt, fernet


# --------------------------------------------------------
# 5. Unlock an Existing Vault
# --------------------------------------------------------

def unlock_vault():
    """
    Load the encrypted vault and ask for the master password.
    The user has three attempts to unlock it.
    """

    if not VAULT_FILE.exists():
        return create_vault()

    try:

        vault_content = json.loads(
            VAULT_FILE.read_text(encoding="utf-8")
        )

        salt = base64.b64decode(
            vault_content["salt"],
            validate=True
        )

        encrypted_data = vault_content["data"].encode("utf-8")

        if len(salt) != 16:
            raise ValueError("Invalid salt.")

    except (OSError, ValueError, KeyError, TypeError):
        print("Vault file is damaged or invalid.")
        return None

    for attempt in range(MAX_ATTEMPTS):

        master_password = getpass("Enter master password: ")

        key = derive_key(master_password, salt)

        fernet = Fernet(key)

        try:

            decrypted_data = fernet.decrypt(encrypted_data)

            data = json.loads(decrypted_data.decode("utf-8"))

            if not isinstance(data, dict):
                raise ValueError("Invalid vault data.")

            print("\nVault unlocked successfully!")

            return data, salt, fernet

        except (InvalidToken, ValueError, UnicodeDecodeError):
            remaining = MAX_ATTEMPTS - attempt - 1

            print("Incorrect password or invalid vault data.")

            if remaining > 0:
                print(f"Attempts remaining: {remaining}")

    print("\nVault locked. Restart the program to try again.")

    return None


# --------------------------------------------------------
# 6. Generate a Strong Password
# --------------------------------------------------------

def generate_password(length=16):
    """
    Generate a random password containing lowercase,
    uppercase, numeric, and special characters.
    """

    if length < 12:
        raise ValueError("Password length must be at least 12.")

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = "!@#$%^&*()-_=+"

    characters = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(symbols)
    ]

    all_characters = lowercase + uppercase + digits + symbols

    for _ in range(length - 4):
        characters.append(secrets.choice(all_characters))

    secrets.SystemRandom().shuffle(characters)

    return "".join(characters)


# --------------------------------------------------------
# 7. Check Password Strength
# --------------------------------------------------------

def check_password_strength(password):
    """
    Evaluate password strength based on length
    and character variety.
    """

    score = 0

    if len(password) >= 12:
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(not char.isalnum() for char in password):
        score += 1

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Medium"

    return "Strong"


# --------------------------------------------------------
# 8. Display Account Information
# --------------------------------------------------------

def display_entry(service, account):

    print("\n--------------------------------")
    print(f"Website: {service}")
    print(f"Username: {account['username']}")
    print(f"Password: {account['password']}")
    print("--------------------------------")


# --------------------------------------------------------
# 9. Add a New Password
# --------------------------------------------------------

def add_password(data):

    service = input("Website or service name: ").strip()

    if not service:
        print("Service name cannot be empty.")
        return False

    if service in data:
        print("This service already exists.")
        return False

    username = input("Username: ").strip()

    if not username:
        print("Username cannot be empty.")
        return False

    print("\n1. Generate a strong password")
    print("2. Enter your own password")

    choice = input("Choose an option: ")

    if choice == "1":

        try:
            length = int(input("Password length (minimum 12): "))
            password = generate_password(length)

        except ValueError:
            print("Invalid password length.")
            return False

        print(f"\nGenerated password: {password}")

    elif choice == "2":

        password = getpass("Enter password: ")

        if not password:
            print("Password cannot be empty.")
            return False

    else:
        print("Invalid option.")
        return False

    data[service] = {
        "username": username,
        "password": password
    }

    print("\nPassword added successfully!")
    print("Password strength:", check_password_strength(password))

    return True


# --------------------------------------------------------
# 10. Search for a Password
# --------------------------------------------------------

def search_password(data):

    keyword = input("Enter website name to search: ").strip().lower()

    if not keyword:
        print("Search field cannot be empty.")
        return

    results = [
        (service, account)
        for service, account in data.items()
        if keyword in service.lower()
    ]

    if not results:
        print("No matching accounts found.")
        return

    for service, account in results:
        display_entry(service, account)


# --------------------------------------------------------
# 11. Select an Account
# --------------------------------------------------------

def select_entry(data):

    if not data:
        print("Your vault is empty.")
        return None

    services = list(data.keys())

    print("\nSaved Accounts:")

    for index, service in enumerate(services, start=1):
        print(f"{index}. {service}")

    try:
        choice = int(input("Select an account: "))

        if 1 <= choice <= len(services):
            return services[choice - 1]

    except ValueError:
        pass

    print("Invalid selection.")

    return None


# --------------------------------------------------------
# 12. Edit Account Information
# --------------------------------------------------------

def edit_password(data):

    service = select_entry(data)

    if service is None:
        return False

    account = data[service]

    print("\nLeave a field empty to keep its current value.")

    new_username = input("New username: ").strip()

    changed = False

    if new_username:
        account["username"] = new_username
        changed = True

    choice = input("Change password? (y/n): ").strip().lower()

    if choice == "y":

        new_password = getpass("Enter new password: ")

        if new_password:

            account["password"] = new_password

            print(
                "New password strength:",
                check_password_strength(new_password)
            )

            changed = True

    if changed:
        print("\nAccount updated successfully!")
    else:
        print("\nNo changes were made.")

    return changed


# --------------------------------------------------------
# 13. Delete an Account
# --------------------------------------------------------

def delete_password(data):

    service = select_entry(data)

    if service is None:
        return False

    confirmation = input(
        f"Delete account '{service}'? (y/n): "
    ).strip().lower()

    if confirmation == "y":

        del data[service]

        print("Account deleted successfully!")

        return True

    print("Deletion cancelled.")

    return False


# --------------------------------------------------------
# 14. Create an Encrypted Backup
# --------------------------------------------------------

def create_backup():
    """
    Copy the encrypted vault file.
    The backup remains encrypted.
    """

    if not VAULT_FILE.exists():
        print("Vault file does not exist.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    backup_file = Path(f"vault_backup_{timestamp}.enc")

    try:

        shutil.copy2(VAULT_FILE, backup_file)

        print("\nEncrypted backup created successfully!")
        print(f"Backup file: {backup_file}")

    except OSError:
        print("Could not create backup.")


# --------------------------------------------------------
# 15. Main Menu
# --------------------------------------------------------

def main():

    print("=" * 40)
    print("          PASSWORD VAULT")
    print("=" * 40)

    result = unlock_vault()

    if result is None:
        return

    data, salt, fernet = result

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Add Password")
        print("2. Search Password")
        print("3. Edit Password")
        print("4. Delete Password")
        print("5. Generate Password")
        print("6. Check Password Strength")
        print("7. Create Encrypted Backup")
        print("0. Exit")
        print("===============================")

        choice = input("Choose an option: ").strip()

        changed = False

        if choice == "1":
            changed = add_password(data)

        elif choice == "2":
            search_password(data)

        elif choice == "3":
            changed = edit_password(data)

        elif choice == "4":
            changed = delete_password(data)

        elif choice == "5":

            try:

                length = int(
                    input("Enter password length (minimum 12): ")
                )

                password = generate_password(length)

                print("\nGenerated password:", password)
                print("Strength:", check_password_strength(password))

            except ValueError:
                print("Invalid password length.")

        elif choice == "6":

            password = getpass("Enter password to check: ")

            print(
                "Password strength:",
                check_password_strength(password)
            )

        elif choice == "7":
            create_backup()

        elif choice == "0":

            save_vault(data, salt, fernet)

            print("\nVault saved successfully!")
            print("Goodbye!")

            break

        else:
            print("Invalid option. Try again.")

        if changed:
            try:
                save_vault(data, salt, fernet)
                print("Changes saved.")

            except OSError:
                print("Warning: Could not save changes!")


# --------------------------------------------------------
# 16. Program Entry Point
# --------------------------------------------------------

if __name__ == "__main__":
    main()


# ========================================================
# PROJECT DOCUMENTATION
# ========================================================

"""
PROJECT 03: PASSWORD VAULT
Part 1: Python Practical Projects (Projects 1-5)


1. PROJECT OVERVIEW
-------------------
Password Vault is a command-line password manager
developed using Python.

It allows users to store and manage account credentials
inside an encrypted vault file.

The application provides tools for password management
and protects stored information using encryption.


2. MAIN FEATURES
----------------
- Create a new password vault.
- Unlock the vault using a master password.
- Add new account credentials.
- Search for saved accounts.
- Edit existing account information.
- Delete saved accounts.
- Generate strong random passwords.
- Check password strength.
- Create encrypted backups.
- Lock access after three incorrect attempts.


3. PYTHON CONCEPTS USED
-----------------------
This project demonstrates several Python concepts:

- Variables and data types
- Functions and parameters
- Conditional statements
- For and while loops
- Dictionaries and lists
- List comprehensions
- Exception handling
- File handling
- JSON data serialization
- Modules and libraries
- Working with dates and timestamps
- Basic application structure


4. LIBRARIES AND MODULES
------------------------
Standard Python libraries:

- json: Handles JSON data.
- base64: Encodes binary data.
- secrets: Generates secure random values.
- string: Provides character groups.
- shutil: Creates backup copies.
- pathlib: Handles file paths.
- getpass: Receives passwords without displaying them.
- datetime: Generates backup timestamps.

External library:

- cryptography: Provides encryption functionality.


5. ENCRYPTION AND SECURITY
--------------------------
The project uses Fernet symmetric encryption.

PBKDF2HMAC with SHA-256 derives an encryption key
from the user's master password.

A random salt is generated for each new vault.

Encrypted account information is stored in:

vault.enc

The application allows three incorrect master password
attempts before stopping the current login process.

Backup files are copies of the encrypted vault.


6. INSTALLATION
---------------
Install the required library with:

pip install cryptography


7. HOW TO RUN
-------------
Run the application with:

python project-03-password-vault.py

The application creates a new vault if one does not
already exist.

Otherwise, it asks for the master password.


8. PROJECT FILES
----------------
project-03-password-vault.py
    Main application source code and documentation.

requirements.txt
    List of required external Python libraries.

vault.enc
    Encrypted vault data created by the application.

vault_backup_*.enc
    Encrypted backup files.


9. IMPORTANT SECURITY NOTE
--------------------------
This project is an educational example.

Although it uses encryption, it has not undergone
a professional security audit.

It should not be used to store real passwords or
sensitive account information.

The master password should be kept safe because
forgetting it may make the vault data inaccessible.


10. PROJECT AUTHOR
------------------
Created by: Ghazal

Project: Password Vault
Part: Python Practical Projects - Part 1
"""
