peoples = [int(input()) for _ in range(9)]
sub_peoples = sum(peoples) - 100

for i in range(8):
    for j in range(i + 1, 9):
        if peoples[i] + peoples[j] == sub_peoples:
            x, y = i, j
            break

peoples.pop(y)
peoples.pop(x)
peoples.sort()

print(*peoples, sep = "\n")