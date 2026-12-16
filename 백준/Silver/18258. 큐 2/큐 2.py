import sys
from collections import deque

input = sys.stdin.readline

N = int(input())
q = deque()
answer = []

for _ in range(N):
    op = input().split()
    order = op[0]

    if order == "push":
        q.append(int(op[1]))
    elif order == "pop":
        answer.append(q.popleft() if q else -1)
    elif order == "size":
        answer.append(len(q))
    elif order == "empty":
        answer.append(0 if q else 1)
    elif order == "front":
        answer.append(q[0] if q else -1)
    elif order == "back":
        answer.append(q[-1] if q else -1)

print(*answer, sep = "\n")