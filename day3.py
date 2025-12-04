with open('input.txt', 'r') as file:
    count = 0
    for line in file:

        line = line.strip("\n")

        while len(line) > 12:
            found = False
            for i in range(len(line)-1):
                if int(line[i+1]) > int(line[i]):
                    line = line.replace(line[i], "", 1)
                    found = True
                    break

            
            if not found:
                min = 10
                for char in line:
                    if int(char) < min:
                        min = int(char)
                line = line.replace(str(min), "", 1)

        count += int(line)
    print(count)