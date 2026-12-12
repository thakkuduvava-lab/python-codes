# Program 15: Armstrong Number
n = input("Enter a number: ")
total = sum(int(d) ** len(n) for d in n)
print("Armstrong number" if total == int(n) else "Not an Armstrong number")
