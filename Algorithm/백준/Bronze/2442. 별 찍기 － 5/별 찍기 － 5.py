N = int(input())
stars = [[" "] * (2 * N - 1) for _ in range(N)]

for i in range(N):
    for x in range(i + 1):
        stars[i][N - 1 - x] = "*"
        stars[i][N - 1 + x] = "*"

for i in range(N):
    print("".join(stars[i]).rstrip())