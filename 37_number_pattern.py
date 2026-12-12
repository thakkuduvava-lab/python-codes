# Program 37: Number Pattern
rows = int(input("Number of rows: "))
for i in range(1, rows + 1):
    print(" ".join(str(j) for j in range(1, i + 1)))
