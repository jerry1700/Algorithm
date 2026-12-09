N, K = map(int, input().split())
start = K - 1
nums = [i for i in range(1, N + 1)]
answer = []

while len(nums) > 1:
    answer.append(nums.pop(start))

    start = (start + K - 1) % len(nums)

print("<" + ", ".join(map(str, answer + nums)) + ">")