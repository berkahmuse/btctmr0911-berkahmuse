#!/usr/bin/env python3
"""BTC Tomorrow: bearish rejection call — exact close, one liquidation catalyst."""

import os
from pathlib import Path

LINE = (
    "BTC closes tomorrow at $47,840: rejected at $51,100, leveraged "
    "bounce longs liquidate and their forced selling breaks $48,000 support."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip() == LINE and LINE.endswith(".")
    text = LINE + "\n"
    assert 1 <= len(text) <= 160, f"gate is 1-160 chars, got {len(text)}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
