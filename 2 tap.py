fin = open('mailbox.txt', 'r')
lines = fin.readlines()
counter = 0
foud = open('output.txt', 'w')

for line in lines:
    if line.startswith('Details:'):
        a = line.strip().split('rev=')
        if len(a) == 2:
            print(a[1])
            counter += 1
            foud.write(a[1] + '\n')

print(counter)
fin.close()
foud.close()