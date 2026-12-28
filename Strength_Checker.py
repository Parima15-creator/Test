import re

password = input("Enter your password: ")
strength = 0


if len(password) >= 8:
    strength += 1
else:
    print("• Too short")

if re.search(r"[A-Z]", password):
    strength += 1
else:
    print("• No uppercase letter")

if re.search(r"[a-z]", password):
    strength += 1
else:
    print("• No lowercase letter")

if re.search(r"[0-9]", password):
    strength += 1
else:
    print("• No number")

if re.search(r"[@$!%*?&]", password):
    strength += 1
else:
    print("• No special character")



# Check against common password list
try:
    with open("common_passwords.txt", "r") as file:
        common_passwords = file.read().splitlines()

    if password.lower() in common_passwords:
        print("• Found in common password list (high risk)")
        strength = 0  # override strength
except FileNotFoundError:
    print("Common password file not found.")




if strength <= 2:
    print("\nPassword Strength: Weak")
elif strength == 3 or strength == 4:
    print("\nPassword Strength: Medium")
else:
    print("\nPassword Strength: Strong")
