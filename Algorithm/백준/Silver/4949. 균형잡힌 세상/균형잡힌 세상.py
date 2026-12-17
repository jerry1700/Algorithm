answer = []
pairs = {")": "(", "]": "["}

while True:
    s = input()

    if s == ".":
        break

    stack = []
    valid = True

    for c in s:
        if c in "([":
            stack.append(c)
        elif c in ")]":
            if not stack or stack[-1] != pairs[c]:
                valid = False
                break

            stack.pop()

    answer.append("yes" if valid and not stack else "no")

print(*answer, sep="\n")