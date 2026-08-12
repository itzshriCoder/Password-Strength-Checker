from entropy import calculate_entropy

password = input("Enter password: ")

print("Entropy:", calculate_entropy(password), "bits")