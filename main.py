# Entry: error 404 untuk motivasi yang hilang.
import os

ENTRY = (
    "ERROR 404: Motivasi tidak ditemukan. Coba restart dengan kopi, "
    "atau tekan 'nanti saja' untuk menunda update kehidupan."
)
LIMIT = 180


def main():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} > {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
