import heapq

FILENAME = "day12/input.txt"
# FILENAME = "day12/example.txt"

f = open(FILENAME, "r", encoding="utf-8").read()
rooms = [s.splitlines() for s in f.split("\n\n")]
rooms = [rooms[i:i+3] for i in range(0, len(rooms), 3)]
width = len(rooms[0][1])

c = {}
for i in range(10):
    nc = {}
    for r in rooms:
        n, g = r[0][-1][-3], r[1 if i else 2]
        opt = (
            (width//2, 0, "t"),
            (width//2, width-1, "b"),
            (0, width//2, "l"),
            (width-1, width//2, "r"),
        )
        for s in opt:
            q, v = [(0,)+s], {s: 0}
            while q:
                d, x, y, e = heapq.heappop(q)
                opts = (
                    (x-1, y, "r", "l"),
                    (x+1, y, "l", "r"),
                    (x, y-1, "b", "t"),
                    (x, y+1, "t", "b"),
                )
                for nx, ny, ne, ex in opts:
                    nd = None
                    if not i and g[y][x] == '.':
                        nd = d + 1
                    elif i and g[y][x] + e + ex in c:
                        nd = d + 1 + c[g[y][x] + e + ex]
                    if nd and ((nx, ny, ne) not in v or v[(nx, ny, ne)] > nd):
                        v[(nx, ny, ne)] = nd
                        if 0 <= ny < width and 0 <= nx < width:
                            heapq.heappush(q, (nd, nx, ny, ne))
            if (width // 2, -1, "b") in v:
                nc[n + s[-1] + "t"] = v[(width//2, -1, "b")] - 1
            if (width // 2, width, "t") in v:
                nc[n + s[-1] + "b"] = v[(width//2, width, "t")] - 1
            if (-1, width // 2, "r") in v:
                nc[n + s[-1] + "l"] = v[(-1, width//2, "r")] - 1
            if (width, width // 2, "l") in v:
                nc[n + s[-1] + "r"] = v[(width, width//2, "l")] - 1
    c = nc

print(c["Tlr"])