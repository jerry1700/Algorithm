import sys
from collections import deque

def input():
    return sys.stdin.readline().rstrip()

T = int(input())
answer = []

for _ in range(T):
    p = input()
    n = int(input())
    nums = input()[1:-1]
    nums = deque(nums.split(",")) if n else deque([])
    rev = False
    error = False

    for op in p:
        if op == "R":
            if rev:
                rev = False
            else:
                rev = True
        elif op == "D":
            if nums:
                if rev:
                    nums.pop()
                else:
                    nums.popleft()
            else:
                error = True
                break

    if error:
        answer.append("error")
    else:
        if rev:
            nums.reverse()
        
        answer.append("[" + ",".join(nums) + "]")

print(*answer, sep="\n")