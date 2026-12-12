# Program 10: Count Vowels
s = input("Enter a string: ").lower()
print("Vowels:", sum(1 for ch in s if ch in "aeiou"))
