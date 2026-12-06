n = int(input())
a = []
for i in range(n):
    p = int(input())
    a.append(p)

b = []
c = 0

for i in a:
    if i not in b:
        if i >= 1 and i <= n:
            b.append(i)
        else:
            c += 1
    else:
        c += 1

print(sorted(b))

absent = []
for i in range(1, n + 1):
    if i not in b:
        absent.append(i)

if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", *absent)

print("Proxy:", c)