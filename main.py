import sys, re
# Fastest RLE decoder: C regex finds all (letter, count) pairs in one pass;
# repeated runs are cached so identical (letter, count) pairs expand once.
_cache = {}
def _expand(p):
    r = _cache.get(p)
    if r is None:
        r = p[0] * int(p[1])
        _cache[p] = r
    return r
sys.stdout.buffer.write(b''.join(map(_expand, re.findall(rb'([a-z])(\d+)', sys.stdin.buffer.read()))))
