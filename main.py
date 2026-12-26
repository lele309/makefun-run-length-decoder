import os
import re

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()
out = b"".join(c * int(n) for c, n in re.findall(rb"([a-z])(\d+)", data)) + b"\n"
os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-3] + ".out", "wb") as f:
    f.write(out)
