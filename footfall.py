n = int(input())
a = []
for i in range(n):
    p = int(input())
    a.append(p)
l = 0
c = 1
maxi = 1
pos = 1
for i in range(len(a)-1):
    if a[i] < a[i+1]:
        c += 1

        if c > maxi:
            maxi = c
            pos = i - c + 3
    else:
        c = 1
print(maxi, pos)