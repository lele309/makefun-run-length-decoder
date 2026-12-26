import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()
if data[-1:] == b"\n":
    data = data[:-1]
out = []
app = out.append
i = 0
L = len(data)
if L > 4096:
    CH = [bytes((c,)) for c in range(256)]
    while i < L:
        c = CH[data[i]]
        i += 1
        n = data[i] - 48
        i += 1
        while i < L and 48 <= data[i] <= 57:
            n = n * 10 + data[i] - 48
            i += 1
        app(c * n)
else:
    while i < L:
        c = data[i:i + 1]
        i += 1
        n = data[i] - 48
        i += 1
        while i < L and 48 <= data[i] <= 57:
            n = n * 10 + data[i] - 48
            i += 1
        app(c * n)
app(b"\n")
os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-3] + ".out", "wb") as f:
    f.write(b"".join(out))
