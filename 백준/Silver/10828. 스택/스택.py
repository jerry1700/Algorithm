N = int(input())
stack = []

for _ in range(N):
    op = list(input().split())
    order = op[0]

    if order == "push":
        stack.append(int(op[1]))
    elif order == "pop":
        if stack:
            print(stack.pop())
        else:
            print(-1)
    elif order == "size":
        print(len(stack))
    elif order == "empty":
        if stack:
            print(0)
        else:
            print(1)
    elif order == "top":
        if stack:
            print(stack[-1])
        else:
            print(-1)