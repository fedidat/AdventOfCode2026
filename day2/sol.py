from collections import defaultdict

PATTERN = "roygbv"
FILENAME = "day2/input.txt"
f = open(FILENAME, "r", encoding="utf-8").read().strip()

dist = 0
pos = 0
for c in f:
    dist += 1
    pos = (pos + 1) % len(PATTERN)
    while c != PATTERN[pos]:
        dist += 1
        pos = (pos + 1) % len(PATTERN)
print(dist)

dist = 0
pos = 0
available = defaultdict(int)
for c in f:
    available[c] += 1
while available:
    dist += 1
    pos = (pos + 1) % len(PATTERN)

    candidatepos = (pos - 1) % len(PATTERN)
    while candidatepos != pos:
        if PATTERN[candidatepos] in available and available[PATTERN[candidatepos]] > 0:
            available[PATTERN[candidatepos]] -= 1
            if available[PATTERN[candidatepos]] == 0:
                del available[PATTERN[candidatepos]]
            break
        candidatepos = (candidatepos - 1) % len(PATTERN)

    while PATTERN[pos] != PATTERN[candidatepos]:
        dist += 1
        pos = (pos + 1) % len(PATTERN)
print(dist)
