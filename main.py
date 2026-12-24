"""The Funniest One-Line Excuse Your Wi-Fi Router Gave.

The router treats a DHCP lease like a tenancy: when the lease
expires mid-call, this petty landlord in a plastic box evicts
the call on the spot, with no notice and no apology tour.
"""

from pathlib import Path

LINE = (
    "Sorry — your IP lease expired, and as a petty landlord "
    "in a plastic box, I evicted your call without notice."
)


def write_line() -> None:
    # Gate: UTF-8, one line, 1-160 characters, not only white space.
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-empty line")
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(LINE)}")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_line()
