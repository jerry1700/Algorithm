N = int(input())
start = ord("a")

for _ in range(N):
    s1, s2 = map(str, input().split())
    list1 = [0] * 26
    list2 = [0] * 26

    for s in s1:
        list1[ord(s) - start] += 1

    for s in s2:
        list2[ord(s) - start] += 1

    if list1 == list2:
        print("Possible")
    else:
        print("Impossible")