import os
import sys
from heapq import heappop, heappush


def solve() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))

    pos = 0
    t = nums[pos]
    pos += 1
    lines = []
    push = heappush
    pop = heappop
    for _ in range(t):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = nums[pos]
            v = nums[pos + 1]
            w = nums[pos + 2]
            pos += 3
            if u != v or w == 0:
                # A positive self-loop can never shorten a path; a zero
                # self-loop changes nothing either, but keep the logic
                # simple: only real edges are stored.
                if u != v:
                    adj[u].append((v, w))
        inf = float("inf")
        dist = [inf] * n
        heap = []
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                push(heap, (0, h))
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        reached = 0
        total = 0
        for d in dist:
            if d != inf:
                reached += 1
                total += d
        lines.append(f"{reached} {total}")

    with open(os.path.join(out_dir, name.replace(".in", ".out")), "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    solve()
