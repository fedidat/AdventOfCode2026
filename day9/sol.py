FILENAME = "day9/input.txt"
# FILENAME = "day9/example2.txt"
# FILENAME = "day9/example.txt"

f = open(FILENAME, "r", encoding="utf-8").read().splitlines()

dirs = {1, -1, 1j, -1j}
traces = {
    "#": set(),
    ".": dirs,
    "|": {1j,-1j},
    "-": {1,-1},
    "F": {1,1j},
    "7": {-1,1j},
    "L": {1,-1j},
    "J": {-1,-1j},
}
costs = [(traces[e], n) for e, n in zip("|-F7LJ", [2, 3, 5, 7, 11, 13])]

grid = {}
for y, r in enumerate(f):
    for x, e in enumerate(r.strip()):
        grid[x + y*1j] = traces[e]

def resolve(part2):
    old = {}
    while old != grid:
        old = grid.copy()
        for p, ds in grid.items():
            if len(ds) <= 2:
                continue
            np = {d for d in ds if -d in grid.get(p+d, ())}
            nk = {d for d in np if len(grid[p+d]) == 2}

            if len(nk) == 2:
                np = nk
            elif part2 and len(nk) == 1 and len(np) > 2:
                f, b = p + next(iter(nk)), p
                while len(grid[f]) == 2:
                    f, b = f + next(iter(grid[f]-{b-f})), f
                np.discard(f - p)
            grid[p] = np

    total = 0
    for p, ds in grid.items():
        for d, cost in costs:
            if ds == d:
                total += int(cost * (1 + 1000 * p.real + p.imag))
    print(total)

resolve(False)
resolve(True)
