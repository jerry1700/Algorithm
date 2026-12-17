answer = []

while True:
    s = input()

    if s == ".":
        break

    stack = []

    for i in s:
        if i in "([":
            stack.append(i)
        elif i == ")":
            if stack and stack[-1] == "(":
                stack.pop()
            else:
                stack.append(i)
        elif i == "]":
            if stack and stack[-1] == "[":
                stack.pop()
            else:
                stack.append(i)

    if stack:
        answer.append("no")
    else:
        answer.append("yes")

print(*answer, sep="\n")