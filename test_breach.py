from breach_checker import check_breach

password = input("Enter password: ")

breached, count = check_breach(password)

if breached:
    print(f"⚠ Password found {count} times in data breaches.")
else:
    print("✅ Password is safe.")