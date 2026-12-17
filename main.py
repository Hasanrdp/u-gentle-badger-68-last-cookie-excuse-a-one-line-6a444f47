"""Last Cookie Excuse entry: writes one funny excuse line to /output/entry.txt."""

import hashlib
from pathlib import Path

LINE = (
    "I ate it for peace: three adults were circling "
    "the last cookie like it owed them money."
)
EXPECTED_BYTES = 87
EXPECTED_SHA256 = "3c39ca555f6d76ca0a5132771c50819eff30c37bcc226b0ad823c9375b274c0f"


def main() -> None:
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(LINE) <= 120
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
