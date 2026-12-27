"""Write the one-line entry to /output/entry.txt."""

from pathlib import Path

LINE = (
    "'A Case of You' — Joni Mitchell, six winters of night buses, "
    "one earbud in, longer than any other song; at 1:47, "
    "'part of you pours out of me,' I rewind like someone said my name."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
