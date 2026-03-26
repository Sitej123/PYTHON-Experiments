n = int(input("Enter the order of the matrix(n) :"))
matrix = []
print("Enter matrix elements :")
for i in range(n) :
    row = []
    for j in range(n) :
        row.append(int(input(f"Enter element [{i}] [{j}]")))
    matrix.append(row)
print("\n original matrix:")
for row in matrix:
    print(row)
print("\n Transpose of the matrix:")
for i in range(n):
    for j in range(n):
        print(matrix [i][j],end=" ")
    print()