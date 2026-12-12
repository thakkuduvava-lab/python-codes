# Program 26: Remove Duplicates
items = input("Enter items separated by spaces: ").split()
print("Unique:", list(dict.fromkeys(items)))
