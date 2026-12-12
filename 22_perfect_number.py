# Program 22: Perfect Number
n = int(input("Enter a number: "))
s = sum(i for i in range(1, n) if n % i == 0)
print("Perfect number" if s == n else "Not a perfect number")
