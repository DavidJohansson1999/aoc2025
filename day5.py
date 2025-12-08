import re

with open('input.txt', 'r') as file:
    rules = []
    for line in file:
        if line == '\n':
            break

        n1,n2 = re.findall(r'\d+', line)
        rules.append((int(n1),int(n2)))

for i in range(len(rules)):
    s,e = rules[i]
    for j in range(len(rules)):
        if i == j:
            continue
        sc,ec = rules[j]
        if sc <= s <= ec or sc <= e <= ec: # If rules are overlapping
            rules[j] = (min(s,sc), max(e,ec)) # Merge
            rules[i] = (0,0) # Remove, its merged now

freshIDs = 0
for s,e in rules:
    if s == e == 0:
        continue # Removed ones
    freshIDs += (e-s)+1
print(freshIDs)