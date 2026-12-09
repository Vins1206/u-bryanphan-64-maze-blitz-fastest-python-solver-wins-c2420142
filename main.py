import os
import sys

INF = 1 << 30


def main():
    # Grading runs file mode: read /input/<id>.in, write /output/<id>.out.
    # Without an input file (e.g. the listing's sample check), fall back
    # to reading stdin and writing stdout, so the same program passes
    # both. In grading /input always holds the test file, so the
    # fallback never triggers there.
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        fn = sorted(names)[0]
        with open("/input/" + fn, "rb") as f:
            toks = f.read().split()
        out_path = "/output/" + (fn[:-3] if fn.endswith(".in") else fn) + ".out"
        to_file = True
    else:
        toks = sys.stdin.buffer.read().split()
        out_path = ""
        to_file = False
    if not toks:
        return
    t = int(toks[0])
    p = 1
    ans = []
    for _ in range(t):
        R = int(toks[p])
        C = int(toks[p + 1])
        p += 2
        rows = toks[p:p + R]
        p += R
        W = C + 2
        g = bytearray(b"#") * (W * (R + 2))
        s = e = -1
        for r in range(R):
            row = rows[r]
            base = (r + 1) * W + 1
            g[base:base + C] = row
            j = row.find(b"S")
            if j >= 0:
                s = base + j
            j = row.find(b"E")
            if j >= 0:
                e = base + j
        if s < 0 or e < 0:
            ans.append("-1")
            continue
        dist = [0] * (W * (R + 2))
        dist[s] = 1
        dist[e] = -1
        g[s] = 1
        g[e] = 2
        fs = [s]
        fe = [e]
        cs = 0
        ce = 0
        best = INF
        while fs and fe:
            if best < INF and cs + ce >= best:
                break
            if len(fs) <= len(fe):
                cs += 1
                ncs = cs + 1
                nxt = []
                ap = nxt.append
                lb = INF
                for u in fs:
                    v = u - 1
                    gv = g[v]
                    if gv == 46:
                        g[v] = 1
                        dist[v] = ncs
                        ap(v)
                    elif gv == 2:
                        tot = cs - dist[v] - 1
                        if tot < lb:
                            lb = tot
                    v = u + 1
                    gv = g[v]
                    if gv == 46:
                        g[v] = 1
                        dist[v] = ncs
                        ap(v)
                    elif gv == 2:
                        tot = cs - dist[v] - 1
                        if tot < lb:
                            lb = tot
                    v = u - W
                    gv = g[v]
                    if gv == 46:
                        g[v] = 1
                        dist[v] = ncs
                        ap(v)
                    elif gv == 2:
                        tot = cs - dist[v] - 1
                        if tot < lb:
                            lb = tot
                    v = u + W
                    gv = g[v]
                    if gv == 46:
                        g[v] = 1
                        dist[v] = ncs
                        ap(v)
                    elif gv == 2:
                        tot = cs - dist[v] - 1
                        if tot < lb:
                            lb = tot
                if lb < best:
                    best = lb
                fs = nxt
            else:
                ce += 1
                nce = -(ce + 1)
                nxt = []
                ap = nxt.append
                lb = INF
                for u in fe:
                    v = u - 1
                    gv = g[v]
                    if gv == 46:
                        g[v] = 2
                        dist[v] = nce
                        ap(v)
                    elif gv == 1:
                        tot = dist[v] + ce - 1
                        if tot < lb:
                            lb = tot
                    v = u + 1
                    gv = g[v]
                    if gv == 46:
                        g[v] = 2
                        dist[v] = nce
                        ap(v)
                    elif gv == 1:
                        tot = dist[v] + ce - 1
                        if tot < lb:
                            lb = tot
                    v = u - W
                    gv = g[v]
                    if gv == 46:
                        g[v] = 2
                        dist[v] = nce
                        ap(v)
                    elif gv == 1:
                        tot = dist[v] + ce - 1
                        if tot < lb:
                            lb = tot
                    v = u + W
                    gv = g[v]
                    if gv == 46:
                        g[v] = 2
                        dist[v] = nce
                        ap(v)
                    elif gv == 1:
                        tot = dist[v] + ce - 1
                        if tot < lb:
                            lb = tot
                if lb < best:
                    best = lb
                fe = nxt
        ans.append(str(best if best < INF else -1))
    data = ("\n".join(ans) + "\n").encode()
    if to_file:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(data)
    else:
        sys.stdout.buffer.write(data)


main()
