import os

_t = bytearray(b"0" * 256)
_t[46] = _t[83] = _t[69] = 49
TAB = bytes(_t)


def bitset_try(block, W, s, e, cap, abort_front, abort_until):
    total = len(block)
    open_mask = int(block.translate(TAB), 2)
    start = 1 << (total - 1 - s)
    target = 1 << (total - 1 - e)
    unvis = open_mask ^ start
    f = start
    d = 0
    while f:
        d += 1
        if d > cap:
            return None
        f = ((f << 1) | (f >> 1) | (f << W) | (f >> W)) & unvis
        if f & target:
            return d
        unvis ^= f
        if d & 63 == 0 and 128 <= d < abort_until and f.bit_count() < abort_front:
            return None
    return -1


def solve(block):
    n = len(block)
    nl = block.find(b"\n")
    W = (nl if nl >= 0 else n) + 1
    s = block.find(b"S")
    e = block.find(b"E")
    sr, sc = divmod(s, W)
    er, ec = divmod(e, W)
    manh = abs(sr - er) + abs(sc - ec)
    thr = n // 2000
    if thr < 16:
        thr = 16
    be = n // 1900
    if be < 16:
        be = 16
    g = bytearray(b"#" * W + block + b"\n" + b"#" * W)
    s += W
    e += W
    g[s] = 35
    g[e] = 46
    front = [s]
    d = 0
    tried = False
    while front:
        if len(front) == 1:
            p = front[0]
            while True:
                cnt = 0
                last = -1
                q = p + 1
                if g[q] == 46:
                    if q == e:
                        return d + 1
                    cnt += 1
                    last = q
                q = p - 1
                if g[q] == 46:
                    if q == e:
                        return d + 1
                    cnt += 1
                    last = q
                q = p + W
                if g[q] == 46:
                    if q == e:
                        return d + 1
                    cnt += 1
                    last = q
                q = p - W
                if g[q] == 46:
                    if q == e:
                        return d + 1
                    cnt += 1
                    last = q
                if cnt == 1:
                    p = last
                    g[p] = 35
                    d += 1
                    continue
                if cnt == 0:
                    return -1
                nxt = []
                for q in (p + 1, p - 1, p + W, p - W):
                    if g[q] == 46:
                        g[q] = 35
                        nxt.append(q)
                front = nxt
                d += 1
                break
            continue
        d += 1
        nxt = []
        ap = nxt.append
        for p in front:
            q = p + 1
            if g[q] == 46:
                if q == e:
                    return d
                g[q] = 35
                ap(q)
            q = p - 1
            if g[q] == 46:
                if q == e:
                    return d
                g[q] = 35
                ap(q)
            q = p + W
            if g[q] == 46:
                if q == e:
                    return d
                g[q] = 35
                ap(q)
            q = p - W
            if g[q] == 46:
                if q == e:
                    return d
                g[q] = 35
                ap(q)
        ln = len(nxt)
        if ln > thr and not tried and d >= 12 and ln * 3 > d:
            tried = True
            cap = int(2240 * g.count(46) / n) + 50
            ans = bitset_try(block, W, s - W, e - W, cap, be * 3 // 10, manh * 4 // 5)
            if ans is not None:
                return ans
        front = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = [str(solve(block)) for block in data.strip().split(b"\n\n")]
    with open(os.path.join(out_dir, name[:-2] + "out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


main()
