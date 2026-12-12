import os
from pathlib import Path

# A dying laptop spends its last breath on the one secret
# the whole office deserved to hear.
LINE = "At 1%, fan screaming, tell Dave: the HP-402 printer was the office snitch all along."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
