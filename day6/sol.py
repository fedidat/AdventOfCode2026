target = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}
target_coord = 2026
FILENAME = "day6/input.txt"

#target = {
#    1: (11, 20),
#    2: (10, 22),
#    3: (12, 20),
#}
#target_coord = 7
#FILENAME = "day6/example.txt"

f = open(FILENAME, "r", encoding="utf-8").read().splitlines()
conns = {}
for l in f:
    a, b = l.split("-")
    connected = b.split(',')
    conns[int(a)] = set([int(x) for x in connected])
nodes = set(conns.keys())
for c in nodes:
    for a in conns[c]:
        if a not in conns:
            conns[a] = set()
        conns[a].add(c)

corners = [k for k, v in conns.items() if len(v) == 2]

grid = []
def getrow1():
    row = []
    cur = corners[0]
    while True:
        row.append(cur)
        for c in conns[cur]:
            if len(conns[c]) == 4 or c == corners[0] or c in row:
                continue
            if len(conns[c]) == 3:
                cur = c
                break
            if c in corners:
                row.append(c)
                return row
def get_next_row(row, lastrow):
    nextrow = []
    for c in row:
        for n in conns[c]:
            if n not in lastrow and n not in row:
                nextrow.append(n)
    return nextrow
grid.append(getrow1())
grid.append(get_next_row(grid[0], []))
for i in range(2, len(grid[0])):
    grid.append(get_next_row(grid[i-1], grid[i-2]))
print(grid[len(grid)//2][len(grid)//2])

def find_orientation(g):
    for _rot in range(4):
        for flip in [False, True]:
            cur = [row[::-1] for row in g] if flip else g
            coords = {}
            for y, row in enumerate(cur):
                for x, val in enumerate(row):
                    if val in (1, 2, 3, target_coord):
                        coords[val] = (y, x)
            dy = target[1][0] - coords[1][0]
            dx = target[1][1] - coords[1][1]
            if all((coords[k][0] + dy, coords[k][1] + dx) == target[k] for k in target):
                print(coords[target_coord][0] + dy, ',', coords[target_coord][1] + dx, sep='')
                return
        g = [list(row) for row in zip(*g[::-1])]
find_orientation(grid)
