n = int(input())
sequence = [int(input()) for _ in range(n)]

stack = []
answer = []
next_num = 1
can = True

for s in sequence:
    while next_num <= s:
        stack.append(next_num)
        answer.append("+")
        next_num += 1

    if stack and stack[-1] == s:
        stack.pop()
        answer.append("-")
    else:
        can = False
        break

if can:
    print(*answer, sep = "\n")
else:
    print("NO")