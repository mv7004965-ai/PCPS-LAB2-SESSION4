# 8. Write a Python program to find the right-angled star pattern using nested loops

rows = int(input("Enter the number of rows: "))
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()