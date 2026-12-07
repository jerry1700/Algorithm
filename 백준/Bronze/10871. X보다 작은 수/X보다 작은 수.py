N, X = map(int, input().split())
nums = list(map(int, input().split()))

answer = [nums[i] for i in range(N) if nums[i] < X]

print(*answer)