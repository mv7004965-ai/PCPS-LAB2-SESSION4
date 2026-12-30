# 12. Write a Python program to print Floyd's triangle using nested loops

rows = int(input("Enter the number of rows: "))

num = 1
for i in range(1, rows + 1):
    for _ in range(i):
        print(num, end=" ")
        num += 1
    print()