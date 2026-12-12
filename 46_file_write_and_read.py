# Program 46: File Write And Read
filename = "notes.txt"
text = input("Enter text to save: ")
with open(filename, "w") as f:
    f.write(text + "\n")
with open(filename) as f:
    print("File contains:", f.read())
