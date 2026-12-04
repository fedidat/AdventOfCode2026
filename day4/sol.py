def is_valid(line, seqlen):
    for seqidx in range(seqlen):
        spaced = set()
        for idx in range(seqidx, len(line), seqlen):
            spaced.add(line[idx])
        if len(spaced - set('?')) > 1:  # different repeating non-wildcard character, fails
            return False
    return True

def min_seq(line):
    for seqlen in range(1, len(line)):
        if is_valid(line, seqlen):
            return seqlen  # success
    return len(line)

FILENAME = "day4/input.txt"
#FILENAME = "day4/example.txt"
f = open(FILENAME, "r", encoding="utf-8").read().strip()

lines = [l.strip() for l in f.split('\n')]
print(lines[:5])
print(f'total: {sum(min_seq(l) for l in lines)}')

merged = f.replace("\n", "")
print(f'total merged: {min_seq(merged)}')
