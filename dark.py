n = input()
l = 0
s = 0
c = 0
p = 0
for i in range(len(n)):
    if n[i] == "0":
        c += 1
        if c == 1:
            p = i + 1
        if c > l:
            l = c
            s = p
    else:
        c = 0
if l == 0:
    print("ALL LIT")
else:
    print(l, s)