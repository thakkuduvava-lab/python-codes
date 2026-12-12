# Program 31: Word Frequency
text = input("Enter a sentence: ").lower().split()
freq = {}
for w in text:
    freq[w] = freq.get(w, 0) + 1
for word, count in freq.items():
    print(word, ":", count)
