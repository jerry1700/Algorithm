s1 = input()
s2 = input()
cnts = [0] * 26
cnt = 0

for s in s1:
    cnts[ord(s) - 97] += 1

for s in s2:
    cnts[ord(s) - 97] -= 1

print(sum([abs(c) for c in cnts]))