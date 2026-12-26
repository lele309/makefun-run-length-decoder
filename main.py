import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()
letters = data.translate(None, b"0123456789\n")
counts = data.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split()
CH = [bytes((c,)) for c in range(256)]
out = b"".join(CH[c] * int(n) for c, n in zip(letters, counts)) + b"\n"
os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-3] + ".out", "wb") as f:
    f.write(out)
