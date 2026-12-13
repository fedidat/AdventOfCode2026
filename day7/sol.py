import z3

FILENAME = "day7/input.txt"
# FILENAME = "day7/example.txt"

s = z3.Solver()
vars_xy = {}

def pt(name):
    if name not in vars_xy:
        vars_xy[name] = (z3.Real(f"{name}_x"), z3.Real(f"{name}_y"))
    return vars_xy[name]

for line in open(FILENAME, "r", encoding="utf-8").read().splitlines():
    if not line.strip():
        continue
    parts = line.split()
    if "is at" in line:
        x, y = (int(v) for v in parts[-1].split(","))
        px, py = pt(parts[0])
        s.add(px == x, py == y)
    elif "between" in line:
        dx, dy = pt(parts[0])
        ex, ey = pt(parts[-3])
        bx, by = pt(parts[-1])
        s.add(2 * dx == ex + bx, 2 * dy == ey + by)
    else:  # from
        bx, by = pt(parts[0])
        ax, ay = pt(parts[-1])
        dx, dy = (int(v) for v in parts[-3].split(","))
        s.add(bx == ax + dx, by == ay + dy)

assert s.check() == z3.sat
m = s.model()

for target in ("SHOVEL", "X"):
    tx, ty = pt(target)
    print(f"{target}: ({m.eval(tx)}, {m.eval(ty)})")
