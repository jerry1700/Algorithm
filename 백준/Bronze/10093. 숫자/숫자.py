A, B = map(int, input().split())

cnt = abs(A - B) - 1
start = min(A, B)

if A == B:
    print(0)
    print()
else:
    print(cnt)
    for i in range(start + 1, start + cnt + 1):
        print(i, end = " ")