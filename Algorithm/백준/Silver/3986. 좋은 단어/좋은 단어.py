N = int(input())
answer = 0

for _ in range(N):
    word = input()
    stack = []

    for w in word:
        if w == "A":
            if stack and stack[-1] == "A":
                stack.pop()
            else:
                stack.append(w)
        elif w == "B":
            if stack and stack[-1] == "B":
                stack.pop()
            else:
                stack.append(w)

    if not stack:
        answer += 1

print(answer)