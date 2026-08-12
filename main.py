from strength_checker import check_password_strength
from entropy import calculate_entropy
from crack_time import estimate_crack_time
from breach_checker import check_password_breach

print("=" * 50)
print("PASSWORD STRENGTH CHECKER")
print("=" * 50)

password = input("Enter your password: ")

score, strength, suggestions = check_password_strength(password)

entropy = calculate_entropy(password)

crack_time = estimate_crack_time(entropy)

breached, occurrences = check_password_breach(password)
if entropy < 40:
    entropy_rating = "Weak"
elif entropy < 60:
    entropy_rating = "Moderate"
elif entropy < 80:
    entropy_rating = "Strong"
else:
    entropy_rating = "Very Strong"

print("\n----- RESULT -----")
print(f"Score: {score}/6")
print(f"Strength: {strength}")
print(f"Entropy: {entropy} bits")
print(f"Entropy Rating: {entropy_rating}")
print(f"Estimated Crack Time: {crack_time}")

# Check for breeching status
if breached:
    print(f"Breach Status         : FOUND")
    print(f"Occurrences           : {occurrences}")
else:
    print("Breach Status         : NOT FOUND")
    
    #check for suggestions
if suggestions:
    print("\nSuggestions:")
    for suggestion in suggestions:
        print(f"- {suggestion}")
else:
    print("\nExcellent! Your password is strong.")
    
