import os

def solve(maze):
    nl = maze.find(b"\n")
    if nl < 0:
        nl = len(maze)
    w = nl + 1
    grid = b"#" * w + maze.replace(b"\n", b"#") + b"#" + b"#" * w
    start = grid.find(83)
    goal = grid.find(69)
    vis = bytearray(len(grid))
    vis[start] = 1
    vis[goal] = 2
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            dist_a += 1
            nxt = []
            add = nxt.append
            for cell in front_a:
                for nb in (cell - 1, cell + 1, cell - w, cell + w):
                    if grid[nb] != 35:
                        mark = vis[nb]
                        if mark == 0:
                            vis[nb] = 1
                            add(nb)
                        elif mark == 2:
                            return dist_a + dist_b
            front_a = nxt
        else:
            dist_b += 1
            nxt = []
            add = nxt.append
            for cell in front_b:
                for nb in (cell - 1, cell + 1, cell - w, cell + w):
                    if grid[nb] != 35:
                        mark = vis[nb]
                        if mark == 0:
                            vis[nb] = 2
                            add(nb)
                        elif mark == 1:
                            return dist_a + dist_b
            front_b = nxt
    return -1

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = []
    for maze in data.rstrip(b"\n").split(b"\n\n"):
        answers.append(str(solve(maze)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name.rsplit(".", 1)[0] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")

if __name__ == "__main__":
    main()
