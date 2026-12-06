n = int(input())
a = []
for i in range(n):
    p = int(input())
    a.append(p)
total = sum(a)
if total % n != 0:
    print(-1)
else:
    c = total // n
    cc = 0
    b = 0
    for i in a:
        if i < c:
            b -= c - i
        else:
            b += i - c

        cc += abs(b)

    print(cc)