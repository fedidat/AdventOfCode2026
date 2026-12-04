class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"({self.x},{self.y})"

    def __hash__(self):
        return hash((self.x, self.y))

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


FILENAME = "day3/input.txt"
#FILENAME = "day3/example2.txt"
f = [l.strip() for l in open(FILENAME, "r", encoding="utf-8").readlines()]
print(f)
trees = set()
sizex = len(f[0])
sizey = len(f)
for y, line in enumerate(f):
    for x, c in enumerate(line):
        if c == "#":
            trees.add(Point(x, y))
print(trees)

total = 0
rotated = 0
for x0 in range(sizex):
    for y0 in range(sizey):
        p = Point(x0, y0)
        if p in trees:
            for dx in range(1, sizex - x0):
                for dy in range(0, sizey - y0):
                    if (
                        Point(x0 + dx, y0 + dy) in trees
                        and Point(x0 - dy, y0 + dx) in trees
                        and Point(x0 + dx - dy, y0 + dx + dy) in trees
                    ):
                        if dy == 0:
                            total += 1
                        rotated += 1
print(f"Total squares found: {total}")
print(f"Total rotated squares found: {rotated}")
