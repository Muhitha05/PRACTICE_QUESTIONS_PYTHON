w = int(input())
n = int(input())
t = 0
c = 0
for i in range(n):
    p = int(input())
    if t + p <= w:
        t += p
        c += 1
    else:
        break
if c == n:
    print("ALL IN", t)
else:
    print(c, t, "WAITING", n-c)