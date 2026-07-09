                                                              # Task 1: Password Strength Checker
password = input("Enter your password for strength checking: ")
length = len(password)

# Checking the conditions
if length < 8:
    print("\n" + "="*40)
    print("Strength: Weak - Your password length is less than 8")
    print("="*40)

else:
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(not char.isalnum() and not char.isspace() for char in password)

# Risk Classification 
    print("\n" + "="*40)
    print("PROJECT 1: DEFENSIVE LOGIC REPORT")

    if has_upper and has_lower and has_digit and has_special:
        print("RESULT: PASS  ")
        print("STRENGTH: STRONG - Absolute Precision Secured ")
    else:
        print("RESULT: RISK DETECTED - Strength: Medium - Some requirements are missing ")
        if not has_upper:   print("- Your password needs at least one uppercase letter")
        if not has_lower:   print("- Your password needs at least one lowercase letter")
        if not has_digit:   print("- Your password needs at least one number")
        if not has_special: print("- Your password needs at least one special symbol")

    print("="*40)