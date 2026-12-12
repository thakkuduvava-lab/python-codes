# Program 14: Sum Of Digits
n = input("Enter a number: ")
print("Sum of digits =", sum(int(d) for d in n if d.isdigit()))
