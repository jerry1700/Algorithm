cnt = [0] * 201
N = int(input())
nums = list(map(int, input().split()))
v = int(input())

for n in nums:
    cnt[n + 100] += 1

print(cnt[v + 100])