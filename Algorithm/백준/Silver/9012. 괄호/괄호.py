N = int(input())

answer = []

for _ in range(N):
    ps = input()
    stack = []

    for s in ps:
        if s == ")":
            if stack and stack[-1] == "(":
                stack.pop()
            else:
                stack.append(s)
        else:
            stack.append(s)

    answer.append("YES" if not stack else "NO")

print(*answer, sep="\n")