FILENAME = "day10/input.txt"
# FILENAME = "day10/example2.txt"
# FILENAME = "day10/example.txt"

f = open(FILENAME, "r", encoding="utf-8").read()
graphs = f.split("\n\n")

part1 = 1
part2 = 1
W = 1000

def p1(moves, todo, bots, dist):
    for u in todo:
        for v in moves[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                todo.append(v)
    return sum(dist[p] for p in bots)

def h(bots, dist):
    return max(dist[b] for b in bots)

def p2(moves, todo, bots, dist):
    fh = h(bots, dist)
    seen = set()
    todo = [[] for _ in range(1000)]
    todo[fh] = [bots]
    while h(bots, dist):
        while not todo[fh]:
            fh += 1
        bots = todo[fh].pop()
        if bots in seen:
            continue
        seen.add(bots)
        g = fh - h(bots, dist) + 1
        for n in zip(*(moves[b] for b in bots)):
            if n not in seen:
                todo[g + h(n, dist)].append(n)
    return fh

for graph in graphs:
    maze = {}
    for y,r in enumerate(graph.splitlines()):
        for x,c in enumerate(r):
            if c != '#':
                maze[x+y*W] = c
    moves = {}
    for p in maze:
        moves[p] = []
        for d in (-1,1,-W,W):
            if p+d in maze:
                moves[p].append(p+d)
    todo = []
    for p, c in maze.items():
        if c == 'S':
            todo.append(p)
    bots = tuple(p for p in maze if maze[p] == '@')
    dist = {p: 0 for p in todo}
    part1 *= p1(moves, todo, bots, dist)
    part2 *= p2(moves, todo, bots, dist)

print(part1, part2)

print(part1, part2)
