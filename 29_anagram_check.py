# Program 29: Anagram Check
a = input("First word: ").lower().replace(" ", "")
b = input("Second word: ").lower().replace(" ", "")
print("Anagrams" if sorted(a) == sorted(b) else "Not anagrams")
