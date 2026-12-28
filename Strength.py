import re


def length_score(password):
    if len(password) >= 12:
        return 3
    elif len(password) >= 8:
        return 1
    return 0


def has_uppercase(password):
    return bool(re.search(r"[A-Z]", password))


def has_lowercase(password):
    return bool(re.search(r"[a-z]", password))


def has_digit(password):
    return bool(re.search(r"[0-9]", password))


def has_special_char(password):
    return bool(re.search(r"[!@#$^&]", password))


def load_common_passwords(filename):
    try:
        with open(filename, "r") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []


def is_common_password(password, common_passwords):
    return password.lower() in common_passwords


def calculate_strength(password, common_passwords):
    score = 0
    feedback = []

    score += length_score(password)

    if len(password) < 8:
        feedback.append("Password is too short (minimum 8 characters)")

    if has_uppercase(password):
        score += 1
    else:
        feedback.append("Missing uppercase letter")

    if has_lowercase(password):
        score += 1
    else:
        feedback.append("Missing lowercase letter")

    if has_digit(password):
        score += 1
    else:
        feedback.append("Missing number")

    if has_special_char(password):
        score += 2
    else:
        feedback.append("Missing special character (@ $ ! % * ? &)")

    if is_common_password(password, common_passwords):
        score = 0
        feedback.append("Password found in common password list (high risk)")

    return score, feedback


def classify_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def main():
    common_passwords = load_common_passwords("common_passwords.txt")
    password = input("Enter your password: ")

    score, feedback = calculate_strength(password, common_passwords)
    strength = classify_strength(score)

    print("\nPassword Strength:", strength)

    if feedback:
        print("\nFeedback:")
        for issue in feedback:
            print("•", issue)


if __name__ == "__main__":
    main()
