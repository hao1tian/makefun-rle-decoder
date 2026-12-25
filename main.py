import os, sys

def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(ind)[0]
    with open(os.path.join(ind, name), "rb") as f:
        data = f.read()
    out = bytearray()
    i = 0
    n = len(data)
    while i < n:
        ch = data[i]
        i += 1
        cnt = 0
        while i < n and 48 <= data[i] <= 57:
            cnt = cnt * 10 + (data[i] - 48)
            i += 1
        out.extend(bytes([ch]) * cnt)
    out.append(10)
    os.makedirs(outd, exist_ok=True)
    with open(os.path.join(outd, name[:-3] + ".out"), "wb") as f:
        f.write(out)

main()
