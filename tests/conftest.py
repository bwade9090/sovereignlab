"""Repository-level offline fixtures shared across the test suite."""

import json
import shutil
from datetime import timedelta
from pathlib import Path

import httpx
import pytest
from pydantic import SecretStr

from sovereignlab.harvest.weekly import HarvestSummary, load_rights_catalog, run_weekly_capture
from sovereignlab.schemas import EditionAvailabilityLedger

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
_INPUT_DIRECTORIES = ("data/manifests", "data/archive", "data/availability", "data/rights")
_REPLAYED_ARCHIVE_PREFIXES = {
    "availableconstraint": "oecd-stes/oecd-stes-availableconstraint-",
    "contentconstraint": "oecd-stes/oecd-stes-contentconstraint-",
    "/200Y108/": "ecos/ecos-200y108-10601-",
    "/301Y017/": "ecos/ecos-301y017-sa000-",
    "statisticsParameterData.do": "kosis/kosis-101-dt-1m25003-t-t10-",
}
# Until the first capture of the 2025=100 KOSIS table is committed, a one-row response in its exact
# shape stands in for its newest archive (ADR 0016).
_KOSIS_FIRST_RESPONSE = json.dumps(
    [
        {
            "ORG_ID": "101",
            "TBL_ID": "DT_1M25003",
            "TBL_NM": "소비자물가지수(2025\uff1d100)",
            "ITM_ID": "T",
            "ITM_NM": "소비자물가지수(2025\uff1d100)",
            "PRD_SE": "M",
            "PRD_DE": "202611",
            "C1": "T10",
            "C1_NM": "전국",
            "DT": "103.36",
        }
    ],
    ensure_ascii=False,
).encode()


@pytest.fixture(scope="session")
def tool_registries():  # -> dict[int, CallableToolRegistry]
    """Every admitted evidence version, by version number."""

    # Imported here so the weekly capture gate, which runs only the data and harvester tests,
    # does not depend on the execution package importing cleanly.
    from sovereignlab.execution import EVIDENCE_VERSIONS, load_committed_callable_tool_registry

    return {
        version: load_committed_callable_tool_registry(REPOSITORY_ROOT, version=version)
        for version in EVIDENCE_VERSIONS
    }


@pytest.fixture(scope="session")
def tool_registry(tool_registries):  # -> CallableToolRegistry
    """Evidence v1, which the committed traces replay."""

    return tool_registries[1]


@pytest.fixture
def committed_kor_rtd_inputs(tmp_path: Path) -> Path:
    """Copy the committed manifests, archives, ledgers, and rights catalogs."""

    for relative in _INPUT_DIRECTORIES:
        shutil.copytree(REPOSITORY_ROOT / relative, tmp_path / relative)
    return tmp_path


@pytest.fixture
def fresh_weekly_capture(committed_kor_rtd_inputs: Path) -> tuple[Path, HarvestSummary]:
    """Append one real harvester capture a week after the newest capture in the repository.

    The mocked providers replay each source's newest archived response bytes, so the run observes
    no new edition while still writing every manifest, archive, and ledger offline. Anchoring to
    the newest capture keeps the fixture valid as real weekly captures accumulate.
    """

    root = committed_kor_rtd_inputs
    archive_root = root / "data" / "archive"
    responses = {}
    for marker, prefix in _REPLAYED_ARCHIVE_PREFIXES.items():
        archives = sorted(archive_root.glob(f"{prefix}*"))
        if not archives and marker == "statisticsParameterData.do":
            responses[marker] = _KOSIS_FIRST_RESPONSE
        else:
            responses[marker] = archives[-1].read_bytes()
    newest_ledger_at = max(
        EditionAvailabilityLedger.model_validate_json(path.read_bytes()).generated_at
        for path in (root / "data" / "availability").glob("oecd-stes-ledger-*.json")
    )
    captured_at = newest_ledger_at + timedelta(days=7)

    def handler(request: httpx.Request) -> httpx.Response:
        matches = [body for marker, body in responses.items() if marker in request.url.path]
        assert len(matches) == 1, request.url.host
        return httpx.Response(200, content=matches[0], request=request)

    with httpx.Client(transport=httpx.MockTransport(handler)) as client:
        summary = run_weekly_capture(
            root,
            client=client,
            ecos_api_key=SecretStr("offline-test-key"),
            kosis_api_key=SecretStr("offline-test-key"),
            rights_catalog=load_rights_catalog(root),
            now=lambda: captured_at,
        )
    return root, summary
