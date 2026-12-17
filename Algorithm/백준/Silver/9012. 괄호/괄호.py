N = int(input())

answer = []
pairs = {")": "(", "]": "["}

for _ in range(N):
    ps = input()
    stack = []

    for s in ps:
        if s in ")]":
            if stack and stack[-1] == pairs[s]:
                stack.pop()
            else:
                stack.append(s)
        else:
            stack.append(s)

    answer.append("YES" if not stack else "NO")

print(*answer, sep="\n")