import sys
from collections import deque

def input():
    return sys.stdin.readline().rstrip()

N = int(input())
q = deque()

for _ in range(N):
    op = input().split()
    order = op[0]

    if order == "push":
        q.append(int(op[1]))
    elif order == "pop":
        print(q.popleft() if q else -1)
    elif order == "size":
        print(len(q))
    elif order == "empty":
        print(0 if q else 1)
    elif order == "front":
        print(q[0] if q else -1)
    elif order == "back":
        print(q[-1] if q else -1)