s1 = input()
s2 = input()
cnts = [0] * 26
start = ord("a")

for s in s1:
    cnts[ord(s) - start] += 1

for s in s2:
    cnts[ord(s) - start] -= 1

print(sum(abs(c) for c in cnts))