import re

with open('input.txt', 'r') as file:
    password = 50
    count = 0
    for line in file:
        lr = line[0]
        num = int(re.findall(r'\d+', line)[0])

        if lr == 'R':
            i = 1
        else:
            i = -1

        while num != 0:
            num -= 1
            password += i*1
            if password > 99:
                password = 0
            elif password < 0:
                password = 99
            if password == 0:
                count += 1

    print(count)