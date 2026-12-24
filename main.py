import os, re
# Fastest RLE decoder v4: C regex finds all (letter, count) pairs in one pass;
# repeated runs are cached so identical (letter, count) pairs expand once.
# Pre-compiled pattern: avoids re-parsing the pattern on every file.
_PAIR = re.compile(rb"([a-z])(\d+)")
# File I/O, not stdin/stdout: the grader mounts one test at /input/<id>.in and
# expects the answer at /output/<id>.out (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
# when run outside a container). Answer is the decoded string + one LF.
_cache = {}
def _expand(p):
    r = _cache.get(p)
    if r is None:
        r = p[0] * int(p[1])
        _cache[p] = r
    return r
inp = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
outp = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(outp, exist_ok=True)
names = sorted(n for n in os.listdir(inp) if n.endswith(".in")) if os.path.isdir(inp) else []
for name in names:
    data = open(os.path.join(inp, name), "rb").read()
    out = b"".join(map(_expand, _PAIR.findall(data))) + b"\n"
    outname = os.path.splitext(name)[0] + ".out"
    open(os.path.join(outp, outname), "wb").write(out)
