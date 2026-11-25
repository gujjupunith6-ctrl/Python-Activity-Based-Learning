# Python Activity-Based Learning
# Case Study 8: Password Policy Validation Engine
# Name: Gujju Punith Venkat Reddy      Roll No: 26000509
# Concepts used: variables, data types, operators, loops, if/elif,
#                strings, lists, tuples, tuple unpacking

print("=" * 72)
print("PASSWORD POLICY VALIDATION ENGINE")
print("Gujju Punith Venkat Reddy | 26000509")
print("=" * 72)

# Rules checked:
# 1. length at least 8
# 2. at least one capital letter
# 3. at least one small letter
# 4. at least one digit
# 5. at least one special character from ! @ # $ %
# 6. no character repeated three times in a row
# 7. must not contain admin, 123 or pass

prohibited = ["admin", "123", "pass"]
special_characters = "!@#$%"

test_sets = [
    ["College@2026", "student123", "Short1!", "Punith@@Red", "Strong#Pass9"],
    ["adminPanel1!", "Aa1!bbbb", "NoDigitsHere", "12345678", "Vijay@2600"],
]

for set_number in range(len(test_sets)):
    passwords = test_sets[set_number]
    print()
    print("-" * 72)
    print("TEST CASE", set_number + 1, "| passwords checked:", len(passwords))
    print("-" * 72)

    valid_count = 0
    for password in passwords:
        errors = []
        if len(password) < 8:
            errors.append("length is less than 8")

        has_upper = False
        has_lower = False
        has_digit = False
        has_special = False
        for character in password:
            if character >= "A" and character <= "Z":
                has_upper = True
            if character >= "a" and character <= "z":
                has_lower = True
            if character >= "0" and character <= "9":
                has_digit = True
            for symbol in special_characters:
                if character == symbol:
                    has_special = True

        if not has_upper:
            errors.append("no capital letter")
        if not has_lower:
            errors.append("no small letter")
        if not has_digit:
            errors.append("no digit")
        if not has_special:
            errors.append("no special character")

        run = 1
        repeated_three = False
        for index in range(1, len(password)):
            if password[index] == password[index - 1]:
                run = run + 1
            else:
                run = 1
            if run >= 3:
                repeated_three = True
        if repeated_three:
            errors.append("character repeated three times")

        for word in prohibited:
            if word in password:
                errors.append("contains prohibited text '" + word + "'")

        print()
        print("  Password:", password)
        if len(errors) == 0:
            print("  Status  : VALID - all seven rules satisfied")
            valid_count = valid_count + 1
        else:
            print("  Status  : REJECTED")
            for error in errors:
                print("     - " + error)

    print()
    print("  Summary:", valid_count, "valid out of", len(passwords), "passwords")

print()
print("=" * 72)
print("END OF PASSWORD POLICY CHECK")
print("=" * 72)
