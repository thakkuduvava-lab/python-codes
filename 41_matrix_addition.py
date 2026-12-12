# Program 41: Matrix Addition
n = int(input("Matrix size (n x n): "))
print("Enter matrix A row by row:")
A = [[int(x) for x in input().split()] for _ in range(n)]
print("Enter matrix B row by row:")
B = [[int(x) for x in input().split()] for _ in range(n)]
print("A + B =")
for i in range(n):
    print([A[i][j] + B[i][j] for j in range(n)])
