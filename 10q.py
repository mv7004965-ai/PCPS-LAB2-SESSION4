# 10. Write a Python program to print a pyramid star pattern using nested loops

rows = int(input("Enter the number of rows: "))

for i in range(1, rows + 1):
    for _ in range(rows - i):
        print(" ", end="")
    for _ in range(2 * i - 1):
        print("*", end="")
    print()