a = input().upper().split()
d = {"T":10, "C":15, "S":12, "V":8, "P":20}
n = {"T":"Tea", "C":"Coffee", "S":"Samosa", "V":"Vada", "P":"Puff"}
total = 0
invalid = 0
for i in a:
    if i in d:
        total += d[i]
    else:
        invalid += 1

for i in d:
    c = a.count(i)
    if c > 0:
        print(n[i], "x", c, "=", c*d[i])

print("Invalid codes:", invalid)
print("Total:", total)