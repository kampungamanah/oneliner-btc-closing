"""Emit the fixed 7 December BTC close call for the bounty harness."""

from pathlib import Path

CALL = (
    "$46,847: short-covering from Sunday's capitulation low stalls "
    "under the $47,314 intraday high, and sellers defending that "
    "retest shelf pin the Binance daily close just beneath it."
)
DESTINATION = Path("/output/entry.txt")


def emit() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    emit()
