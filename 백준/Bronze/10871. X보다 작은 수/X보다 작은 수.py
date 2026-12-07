N, X = map(int, input().split())
nums = list(map(int, input().split()))

answer = [num for num in nums if num < X]

print(*answer)