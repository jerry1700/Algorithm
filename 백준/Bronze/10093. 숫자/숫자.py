A, B = map(int, input().split())

start = min(A, B)
end = max(A, B)

print(max(0, end - start - 1))
print(*range(start + 1, end))