from collections import defaultdict

file = "day1/input.txt"
# file = "day1/example.txt"
f = open(file, "r").read().splitlines()
nums = [int(x) for x in f]
print(nums[:5])

freqs = defaultdict(int)
for i in nums:
    freqs[i] += 1
freqs = dict(sorted(freqs.items(), key=lambda x: x[1], reverse=True))
top3 = list(freqs.keys())[:3]
mult = [top3[0] * top3[1] * top3[2]]
print(top3, mult)
freqs = dict(sorted(freqs.items(), key=lambda x: x[1], reverse=False))
top3 = list(freqs.keys())[:3]
mult = [top3[0] * top3[1] * top3[2]]
print(top3, mult)
