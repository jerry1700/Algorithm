import sys

def input():
    return sys.stdin.readline().rstrip()

left = list(input())
right = []
N = int(input())

for _ in range(N):
    ops = input()
    op = ops[0]

    if op == "L":
        if left:
            right.append(left.pop())
    elif op == "D":
        if right:
            left.append(right.pop())
    elif op == "B":
        if left:
            left.pop()
    elif op == "P":
        left.append(ops[-1])

print("".join(left + right[::-1]))