# Program 42: Matrix Transpose
r = int(input("Rows: "))
M = [[int(x) for x in input().split()] for _ in range(r)]
print("Transpose:")
for row in zip(*M):
    print(list(row))
