FILENAME = "day11/input.txt"
# FILENAME = "day11/example.txt"

f = open(FILENAME, "r", encoding="utf-8").read().splitlines()

for line in ('acc=2026', *f, 'print(acc)'):
    if 'if' in line:
        line += ' else acc'
    exec(line)

cur = [2026, 2027]
pre = []
for l in f[::-1]:
    x, _, y, *cond = l.split()[2:]
    if x == 'acc':
        pre = [b - int(y) for b in cur]
    elif y == 'acc':
        pre = [int(x)-b+1 for b in cur[::-1]]
    if not cond:
        cur = pre
        continue
    cmp, z = cond[2:]
    cut = int(z) + (cmp == '>')
    left, right = (cur, pre) if cmp == '>' else (pre, cur)
    left = [b for b in left if b < cut]
    right = [b for b in right if b > cut]
    cur = left + ([cut] if len(left+right) %2 else []) + right
print(sum(cur[1::2]) - sum(cur[::2]))
