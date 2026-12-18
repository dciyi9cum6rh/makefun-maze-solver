import os

WALL = 35  # '#'
NL = 10    # '\n'
# translate table: '#' -> '1', everything else -> '0'
_TBL = bytes(49 if i == WALL else 48 for i in range(256))


def solve_maze_bitset(maze, cols):
    """Bit-parallel BFS: frontier is a Python int bitmask."""
    flat = maze.replace(b"\n", b"")
    start = flat.find(b"S")
    goal = flat.find(b"E")
    if start < 0 or goal < 0:
        return -1
    blocked = int(flat.translate(_TBL)[::-1], 2)
    n = len(flat)
    blocked |= ~((1 << n) - 1)
    # edge masks
    left = 0
    right = 0
    for r in range(n // cols):
        left |= 1 << (r * cols)
        right |= 1 << (r * cols + cols - 1)
    not_left = ~left
    not_right = ~right
    goal_bit = 1 << goal
    frontier = 1 << start
    blocked |= frontier
    dist = 0
    while frontier:
        dist += 1
        frontier = (
            ((frontier & not_right) << 1)
            | ((frontier & not_left) >> 1)
            | (frontier << cols)
            | (frontier >> cols)
        ) & ~blocked
        if frontier & goal_bit:
            return dist
        blocked |= frontier
    return -1


def solve_maze_bfs(maze, cols):
    """Level BFS on the raw bytes; newline bytes act as walls."""
    stride = cols + 1
    start = maze.find(b"S")
    goal = maze.find(b"E")
    if start < 0 or goal < 0:
        return -1
    seen = bytearray(len(maze))
    seen[start] = 1
    frontier = [start]
    dist = 0
    grid = maze
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for pos in frontier:
            for nb in (pos - 1, pos + 1, pos - stride, pos + stride):
                if 0 <= nb < len(grid) and not seen[nb]:
                    c = grid[nb]
                    if c > WALL:
                        if nb == goal:
                            return dist
                        seen[nb] = 1
                        append(nb)
        frontier = nxt
    return -1


def solve(data):
    if data.endswith(b"\n"):
        data = data[:-1]
    out = []
    for maze in data.split(b"\n\n"):
        nl = maze.find(b"\n")
        cols = nl if nl >= 0 else len(maze)
        if len(maze) > 30000:
            out.append(str(solve_maze_bitset(maze, cols)))
        else:
            out.append(str(solve_maze_bfs(maze, cols)))
    return ("\n".join(out) + "\n").encode()


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    result = solve(data)
    out_name = name.rsplit(".", 1)[0] + ".out" if "." in name else name + ".out"
    with open("/output/" + out_name, "wb") as f:
        f.write(result)


if __name__ == "__main__":
    main()
