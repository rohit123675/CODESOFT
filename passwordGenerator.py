import random

def generate_password():
    print("--- Welcome to the Password Generator ---\n")

    try:
        length = int(input("Enter the desired password length: "))
        if length <= 0:
            print("Length must be positive!")
            return
    except ValueError:
        print("Invalid number!")
        return

    print("\nChoose password complexity:")
    print("1. Only lowercase letters")
    print("2. Lowercase + Uppercase letters")
    print("3. Letters + Numbers")
    print("4. Letters + Numbers + Symbols")

    try:
        level = int(input("Enter your choice (1-4): "))
        if level not in [1, 2, 3, 4]:
            print("Invalid choice!")
            return
    except ValueError:
        print("Invalid number!")
        return

    lowercase = "abcdefghijklmnopqrstuvwxyz"
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    numbers = "0123456789"
    symbols = "!@#$%^&*()_+-=[]{};:,.<>?"

    if level == 1:
        chars = lowercase
    elif level == 2:
        chars = lowercase + uppercase
    elif level == 3:
        chars = lowercase + uppercase + numbers
    else:
        chars = lowercase + uppercase + numbers + symbols

    password = "".join(random.choice(chars) for _ in range(length))

    print("\nGenerated Password:")
    print(password)
    print("\nThank you for using the password generator!")

if __name__ == "__main__":
    generate_password()
