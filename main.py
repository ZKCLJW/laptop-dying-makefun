"""A dying laptop spends its last percent on one accusation."""

import os
from pathlib import Path

# The joke needs three beats in one breath: the absurd workload it
# survived, the farewell it tries to start, and the realization that
# the charger was left at home again -- so even the goodbye is doomed.
LINE = (
    "I survived 4,000 open tabs for this? Tell my charger—"
    "you left it home again, didn't you."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-120 characters.
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
