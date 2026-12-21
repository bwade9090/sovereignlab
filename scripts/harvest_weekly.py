"""Run one append-only KOR-RTD weekly capture from the repository root."""

import argparse
import json
import sys
from pathlib import Path

import httpx

# Hosted runners occasionally time out while connecting to the official API hosts. Retrying only
# connection establishment never resends a request that a provider already received.
CONNECT_RETRIES = 2
# The exit status of a partial capture: written, but with a series left out.
PARTIAL_CAPTURE = 3


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository-root", type=Path, default=Path.cwd())
    parser.add_argument(
        "--allow-partial",
        action="store_true",
        help="leave out an ECOS or KOSIS series that fails instead of writing nothing",
    )
    args = parser.parse_args()
    repository_root = args.repository_root.resolve()
    sys.path.insert(0, str(repository_root / "src"))

    from sovereignlab.config import Settings
    from sovereignlab.harvest.weekly import load_rights_catalog, run_weekly_capture

    settings = Settings()
    rights_catalog = load_rights_catalog(repository_root)
    transport = httpx.HTTPTransport(retries=CONNECT_RETRIES)
    with httpx.Client(transport=transport, follow_redirects=True, timeout=60.0) as client:
        summary = run_weekly_capture(
            repository_root,
            client=client,
            ecos_api_key=settings.ecos_api_key,
            kosis_api_key=settings.kosis_api_key,
            rights_catalog=rights_catalog,
            allow_partial=args.allow_partial,
        )
    print(json.dumps(summary.__dict__, ensure_ascii=False, sort_keys=True))
    if summary.skipped_series:
        print(f"left out: {'; '.join(summary.skipped_series)}", file=sys.stderr)
        sys.exit(PARTIAL_CAPTURE)


if __name__ == "__main__":
    main()
