from collections import deque

N = int(input())
q = deque()
answer = []

for _ in range(N):
    ops = input().split()
    order = ops[0]

    if order == "push_front":
        q.appendleft(int(ops[1]))
    elif order == "push_back":
        q.append(int(ops[1]))
    elif order == "pop_front":
        answer.append(q.popleft() if q else -1)
    elif order == "pop_back":
        answer.append(q.pop() if q else -1)
    elif order == "size":
        answer.append(len(q))
    elif order == "empty":
        answer.append(0 if q else 1)
    elif order == "front":
        answer.append(q[0] if q else -1)
    elif order == "back":
        answer.append(q[-1] if q else -1)

print("\n".join(map(str, answer)))