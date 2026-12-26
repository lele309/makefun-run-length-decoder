import os

name = os.listdir("/input")[0]
fd = os.open("/input/" + name, 0)
data = os.read(fd, 10000000)
os.close(fd)
letters = data.translate(None, b"0123456789\n")
counts = map(int, data.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split())
if len(data) > 20000:
    CH = [bytes((c,)) for c in range(256)]
    out = b"".join(CH[c] * n for c, n in zip(letters, counts)) + b"\n"
else:
    CH = (b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j", b"k", b"l", b"m",
          b"n", b"o", b"p", b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x", b"y", b"z")
    out = b"".join([CH[c - 97] * n for c, n in zip(letters, counts)]) + b"\n"
fd = os.open("/output/" + name[:-3] + ".out", 577)
os.write(fd, out)
os.close(fd)
