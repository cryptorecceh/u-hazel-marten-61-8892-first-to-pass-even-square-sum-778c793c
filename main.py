import os


def solve(data):
    total = 0
    # Parity is decided by the last digit, so odd integers (even
    # 1000-digit ones) never need an int() conversion at all.
    # Even integers go through Python's exact big integers, so
    # squares far beyond 64 bits stay exact.
    for token in data.split():
        if token[-1:] in b"02468":
            value = int(token)
            total += value * value
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = str(solve(data)).encode() + b"\n"
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(answer)


main()
