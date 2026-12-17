N = int(input())
answer = []

for _ in range(N):
    ps = input()
    stack = []

    for s in ps:
        if s == "(":
            stack.append(s)
        elif stack:
            stack.pop()
        else:
            answer.append("NO")
            break
    else:
        answer.append("YES" if not stack else "NO")

print(*answer, sep="\n")