N = input()
nums = [0] * 10

for n in N:
    nums[int(n)] += 1

nums[6] = (nums[6] + nums[9] + 1) // 2
nums.pop()

print(max(nums))