from collections import deque

N, M = map(int, input().split())
nums = deque(range(1, N + 1))
idx = list(map(int, input().split()))
answer = 0

for i in idx:
    left = nums.index(i)
    right = len(nums) - left

    if left < right:
        nums.rotate(-left)
    else:
        nums.rotate(right)
        
    nums.popleft()
    answer += min(left, right)

print(answer)