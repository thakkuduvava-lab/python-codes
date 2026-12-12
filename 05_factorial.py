# Program 5: Factorial
n = int(input("Enter a number: "))
result = 1
for i in range(2, n + 1):
    result *= i
print(f"{n}! = {result}")
