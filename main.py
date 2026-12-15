import os
input = os.environ["MAKEFUN_INPUT_DIR"] + "/"
output = os.environ["MAKEFUN_OUTPUT_DIR"] + "/"
file, = os.listdir(input)
lines = open(input + file).read().split()[1:]
out = open(output + file[:-2] + "out", "w")
while lines:
    rows = int(lines.pop(0))
    cols = int(lines.pop(0)) + 1
    cells = "#".join(lines.pop(0) for row in range(rows)) + "#" * cols
    queue = [cells.find("E")]
    dist = [0] * len(cells)
    for node in queue:
        for nxt in (node + cols, node - cols, node + 1, node - 1):
            if not dist[nxt] and cells[nxt] > "#":
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist[cells.find("S")] or -1, file = out)