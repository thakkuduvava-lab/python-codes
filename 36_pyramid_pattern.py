# Program 36: Pyramid Pattern
rows = int(input("Number of rows: "))
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))
