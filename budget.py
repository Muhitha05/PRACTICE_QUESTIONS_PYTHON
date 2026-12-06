a, b = map(int, input().split())
c = []

for i in range(a):
    p = int(input())
    c.append(p)

count = 0
m = 0

for i in range(a):
    for j in range(i, a):
        if sum(c[i:j+1]) == b:
            count += 1

            if len(c[i:j+1]) > m:
                m = len(c[i:j+1])

if count == 0:
    print("NO STREAK")
else:
    print(count, m)