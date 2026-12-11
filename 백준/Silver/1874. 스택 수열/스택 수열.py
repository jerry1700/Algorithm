n = int(input())
sequence = [int(input()) for _ in range(n)]
nums = list(range(n, 0, -1))
num_list = []
can = True
answer = []

for s in sequence:
    while not num_list or num_list[-1] < s:
        num_list.append(nums.pop())
        answer.append("+")

    if num_list[-1] == s:
        num_list.pop()
        answer.append("-")
    else:
        can = False
        break

if can:
    print(*answer, sep = "\n")
else:
    print("NO")