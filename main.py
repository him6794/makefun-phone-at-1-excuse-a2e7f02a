import os

MESSAGE = (
    "I died at 1% so you wouldn't send \"we need to talk\" at midnight and wake up regretting every word of it."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")

if __name__ == "__main__":
    main()
