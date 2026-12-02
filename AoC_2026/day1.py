## hashmap ID:COUNT
## sort by (or maintain 3) of highest count

nums = []
while (line := input()):
    nums.append(line)

counts = {}

for i in nums:
    counts[i] = counts.get(i, 0) + 1

m1 = 0
m2 = 1
m3 = 2

for key, count in counts.items():
    if count < counts.get(m1, 999):
        m3 = m2
        m2 = m1
        m1 = key
    elif count < counts.get(m2, 999):
        m3 = m2
        m2 = key
    elif count < counts.get(m3, 999):
        m3 = key

print(int(m1) * int(m2) * int(m3))