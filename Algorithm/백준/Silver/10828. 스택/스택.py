N = int(input())
stack = []

for _ in range(N):
    op = input().split()
    order = op[0]

    if order == "push":
        stack.append(int(op[1]))
    elif order == "pop":
        print(stack.pop() if stack else -1)
    elif order == "size":
        print(len(stack))
    elif order == "empty":
        print(int(not stack))
    elif order == "top":
        print(stack[-1] if stack else -1)