import re

with open('input.txt', 'r') as file:
    for line in file:
        if not re.findall(r'\d+', line):
            breakis = []
            for i in range(len(line)):
                if line[i] != ' ' and i != 0:
                    breakis.append(i-1)
            operations = line.split()

with open('input.txt', 'r') as file:
    nums = dict()

    for line in file:
        if line == '\n':
            continue

        ni = re.findall(r'\d+', line)
        if ni:
            maxlen = len(max(ni, key=len))
            i,k = 0,0
            nums_line = [str()]
            for char in line:
                if char == '\n':
                    continue
                if k in breakis:
                    nums_line.append(str())
                    i+=1
                    k+=1
                    continue
                nums_line[i] += char
                k += 1
            
            for i in range(len(nums_line)):
                if i not in nums:
                    nums[i] = []
                nums[i].append(nums_line[i])
    
    for i in nums.keys():
        newnums = dict()
        for num in nums[i]:
            j = 0
            for char in reversed(num):
                if j not in newnums:
                    newnums[j] = str()
                newnums[j] += char
                j += 1
        
        nums[i] = []
        for j in newnums.keys():
            nums[i].append(int(newnums[j]))
    
    count = 0
    for i in nums.keys():
        addon = 0
        for num in nums[i]:
            if operations[i] == '*':
                if addon == 0:
                    addon = num
                else:
                    addon = addon*num
            elif operations[i] == '+':
                addon += num
        count += addon
    print(count)