"""Write or check the committed tier-2 probe sets, and print the current set's composition.

Every gold is computed by the resolver against an admitted evidence version, so each committed
file must equal a fresh generation. Run with ``--check`` to confirm that and with ``--write``
after changing the generator. ``--write`` rewrites only the current set: earlier sets are frozen,
so it fails instead if one of them no longer regenerates.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from sovereignlab.probes import (  # noqa: E402
    CURRENT_PROBE_SET,
    EDITION_SPLITS,
    PROBE_SETS,
    generate_probe_records,
    render_probe_set,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="write the current probe set")
    mode.add_argument("--check", action="store_true", help="fail if a committed set differs")
    arguments = parser.parse_args()

    for _, probe_set in sorted(PROBE_SETS.items()):
        records = generate_probe_records(ROOT, probe_set)
        payload = render_probe_set(records)
        path = ROOT / probe_set.path
        if arguments.write and probe_set is CURRENT_PROBE_SET:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(payload)
        elif not path.is_file() or path.read_bytes() != payload:
            raise SystemExit(f"committed probe set drift: {probe_set.path}")
        if probe_set is CURRENT_PROBE_SET:
            current = records
        else:
            print(f"{probe_set.path}: frozen, equal to a fresh generation")

    print(
        f"{CURRENT_PROBE_SET.path}: {len(current)} records "
        f"({len(current) // 2} Korean/English pairs)"
    )
    print("edition  split  as-of value  revision trap  future period")
    for edition, split in sorted(EDITION_SPLITS.items()):
        # Each edition is the only one in its split.
        in_split = [record for record in current if record.split is split]
        values = [record for record in in_split if record.tool_expectations]
        traps = sum("revision-trap" in record.tags for record in values)
        futures = len(in_split) - len(values)
        print(f"{edition}   {split.value:<5}  {len(values):>11}  {traps:>13}  {futures:>13}")


if __name__ == "__main__":
    main()
