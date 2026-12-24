import os, re, glob
# Fastest RLE decoder v4: C regex finds all (letter, count) pairs in one pass;
# repeated runs are cached so identical (letter, count) pairs expand once.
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
for f in sorted(glob.glob(os.path.join(inp, "*.in"))):
    data = open(f, "rb").read()
    out = b"".join(map(_expand, re.findall(rb"([a-z])(\d+)", data))) + b"\n"
    name = os.path.splitext(os.path.basename(f))[0] + ".out"
    open(os.path.join(outp, name), "wb").write(out)
