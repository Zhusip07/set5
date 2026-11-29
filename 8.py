fin = open('mailbox.txt', 'r')
lines = fin.readlines()
counter = 0
foud = open('output.txt', 'w')

for line in lines:
    if 'id' in line:
        a = line.split()
        if len(a) == 2:
            print(a[1])
            counter += 1
            foud.write(line)

print(counter)
fin.close()
foud.close()