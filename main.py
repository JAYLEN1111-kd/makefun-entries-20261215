import glob, os
from collections import deque

p = glob.glob("/input/*.in")[0]
toks = open(p).read().split()
it = iter(toks)
t = int(next(it))
out = []
for _ in range(t):
    r, c = int(next(it)), int(next(it))
    g = [next(it) for _ in range(r)]
    s = e = None
    for i, row in enumerate(g):
        if "S" in row:
            s = (i, row.index("S"))
        if "E" in row:
            e = (i, row.index("E"))
    dist = [[-1] * c for _ in range(r)]
    dist[s[0]][s[1]] = 0
    q = deque([s])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < r and 0 <= ny < c and g[nx][ny] != "#" and dist[nx][ny] < 0:
                dist[nx][ny] = dist[x][y] + 1
                q.append((nx, ny))
    ans = dist[e[0]][e[1]]
    out.append(str(ans))
os.makedirs("/output", exist_ok=True)
name = os.path.splitext(os.path.basename(p))[0]
open(f"/output/{name}.out", "w").write("\n".join(out) + "\n")
print("\n".join(out))
