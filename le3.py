n=int(input())
for i in range(n):
    for j in range(i+1):
        print(chr(65+j),end=' ')
    print()
for i in range(n-1):
    for j in range(n-1-i):
        print(chr(65+j),end=' ')
    print()