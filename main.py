import os


_TABLE = bytes.maketrans(b'#.SE', b'\x00\x01\x01\x01')


def solve_maze(rows):
    R = len(rows)
    C = len(rows[0])
    W = C + 2
    # d[v]: 0 wall, 1 open unvisited, S-distance+2 (>=2), -(E-distance+1) (<0).
    g = bytearray((R + 2) * W)
    s = e = -1
    for r in range(R):
        row = rows[r]
        off = (r + 1) * W + 1
        g[off:off + C] = row.translate(_TABLE)
        if s < 0:
            i = row.find(b'S')
            if i >= 0:
                s = off + i
        if e < 0:
            i = row.find(b'E')
            if i >= 0:
                e = off + i
    d = list(g)
    d[s] = 2
    d[e] = -1
    # Level-synchronous bidirectional BFS; frontier qa[ha:ea] sits at depth da.
    qa = [s]
    qb = [e]
    ha = hb = 0
    ea = eb = 1
    da = db = 0
    best = 1 << 30
    mW = -W
    while ha < ea and hb < eb:
        if da + db >= best:
            break
        if ea - ha < eb - hb or (ea - ha == eb - hb and da <= db):
            append = qa.append
            while ha < ea and da + db < best:
                da += 1
                nd = da + 2
                while ha < ea:
                    u = qa[ha]
                    ha += 1
                    v = u + mW
                    dv = d[v]
                    if dv == 1:
                        d[v] = nd
                        append(v)
                    elif dv < 0:
                        c = da - dv - 1
                        if c < best:
                            best = c
                    v = u + W
                    dv = d[v]
                    if dv == 1:
                        d[v] = nd
                        append(v)
                    elif dv < 0:
                        c = da - dv - 1
                        if c < best:
                            best = c
                    v = u - 1
                    dv = d[v]
                    if dv == 1:
                        d[v] = nd
                        append(v)
                    elif dv < 0:
                        c = da - dv - 1
                        if c < best:
                            best = c
                    v = u + 1
                    dv = d[v]
                    if dv == 1:
                        d[v] = nd
                        append(v)
                    elif dv < 0:
                        c = da - dv - 1
                        if c < best:
                            best = c
                ea = len(qa)
                if ea - ha > 32:
                    break
        else:
            append = qb.append
            while hb < eb and da + db < best:
                db += 1
                nd = -db - 1
                while hb < eb:
                    u = qb[hb]
                    hb += 1
                    v = u + mW
                    dv = d[v]
                    if dv == 1:
                        d[v] = nd
                        append(v)
                    elif dv >= 2:
                        c = db + dv - 2
                        if c < best:
                            best = c
                    v = u + W
                    dv = d[v]
                    if dv == 1:
                        d[v] = nd
                        append(v)
                    elif dv >= 2:
                        c = db + dv - 2
                        if c < best:
                            best = c
                    v = u - 1
                    dv = d[v]
                    if dv == 1:
                        d[v] = nd
                        append(v)
                    elif dv >= 2:
                        c = db + dv - 2
                        if c < best:
                            best = c
                    v = u + 1
                    dv = d[v]
                    if dv == 1:
                        d[v] = nd
                        append(v)
                    elif dv >= 2:
                        c = db + dv - 2
                        if c < best:
                            best = c
                eb = len(qb)
                if eb - hb > 32:
                    break
    return best if best < (1 << 30) else -1


def main():
    indir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = None
    for fn in os.listdir(indir):
        if fn.endswith('.in'):
            name = fn
            break
    with open(os.path.join(indir, name), 'rb') as f:
        data = f.read()
    answers = []
    if data.strip():
        for chunk in data.rstrip(b'\n').split(b'\n\n'):
            answers.append(solve_maze(chunk.split(b'\n')))
    os.makedirs(outdir, exist_ok=True)
    out = '\n'.join(map(str, answers))
    if out:
        out += '\n'
    with open(os.path.join(outdir, name[:-3] + '.out'), 'wb') as f:
        f.write(out.encode())


if __name__ == '__main__':
    main()
