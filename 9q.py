# 9. Write a Python program to print an inverted right-angled star pattern using nested loops

rows = int(input("Enter the number of rows: "))
for i in range(rows, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()