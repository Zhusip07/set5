import re

with open('mailbox.txt') as f, open('output.txt', 'w') as out:
    for line in f:
        if line.startswith('Details:'):
            m = re.search(r'rev=(\d+)', line)
            if m:
                out.write(m.group(1) + '\n')