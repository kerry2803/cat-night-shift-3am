import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    parts = []
    i = 0
    while True:
        p = os.path.join(HERE, f"data{i}.txt")
        if not os.path.exists(p):
            break
        with open(p, "r", encoding="ascii") as f:
            parts.append(f.read().strip())
        i += 1
    image = base64.b64decode("".join(parts))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(image)
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == image and len(written) > 100000, "read-back mismatch"


if __name__ == "__main__":
    main()
