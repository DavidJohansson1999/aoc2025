import re

with open('input.txt', 'r') as file:
    count = 0
    for line in file:
        nums = line.split(sep=",")
        for num in nums:
            n1,n2 = re.findall(r'\d+', num)
            for n in range(int(n1), int(n2)+1):
                ns = str(n)
                for i in range(1, len(ns)+1//2):
                    chunks = [ns[j:j+i] for j in range(0, len(ns), i)]
                    if chunks.count(chunks[0]) == len(chunks):
                        count += n
                        break
                
    print(count)
