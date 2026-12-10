A = int(input())
B = int(input())
C = int(input())
nums = [0] * 10

for num in str(A * B * C):
    nums[int(num)] += 1

print(*nums, sep = "\n")