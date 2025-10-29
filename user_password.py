import re

def check_password(password):
    errors = []

    if len(password) < 8:
        errors.append("Password is too short. It must be at least 8 characters.")

    if not re.search(r"[A-Z]", password):
        errors.append("Password must include at least one uppercase letter.")

    if not re.search(r"[a-z]", password):
        errors.append("Password must include at least one lowercase letter.")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        errors.append("Password must include at least one special character (!@#$%^&* etc).")

    return errors

while True:
    user_password = input("Enter your password: ")
    issues = check_password(user_password)

    if not issues:
        print("Password accepted!")
        break
    else:
        print("Invalid password. Please fix the following:")
        for issue in issues:
            print(" - " + issue)
        print("Try again.\n")
