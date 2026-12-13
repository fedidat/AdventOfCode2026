FILENAME = "day5/input.txt"
#FILENAME = "day5/example.txt"
f = open(FILENAME, "r", encoding="utf-8").read().strip()

inst = [l[1:-1] for l in f.split(' ')]
print(inst)

def run_inst(val, inst):
    if inst == 'oct': # octal
        return int(oct(val)[2:])
    if inst == 'bksp': # remove units digit
        return int(str(val)[:-1]) if val > 9 else 0
    if inst[0] == '*': # mult
        return val * int(inst[1:])
    if inst[0] == '/': # div
        return val // int(inst[1:])
    if '->' in inst: # replaces
        parts = inst.split('->')
        return int(str(val).replace(parts[0], parts[1]))
    return int(str(val) + inst) # append

def process(part1):
    reached = set()
    totry = [(0, 0)]
    while totry:
        val, depth = totry.pop()
        if val not in reached:
            reached.add(val)
        for i in inst:
            new = run_inst(val, i)
            if (part1 and depth < 3) or (not part1 and new < 10000 and new not in reached):
                totry.append((new, depth + 1))
    print('reached', sum(reached))

process(True)
process(False)