import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path += [str(ROOT / "02-python-for-devsecops"), str(ROOT / "04-containers")]

from secrets_scanner import scan  # noqa: E402
from trivy_gate import blocking  # noqa: E402


def test_scanner_finds_fake_key(tmp_path):
    (tmp_path / "app.env").write_text("KEY=" + "AKIA" + "A" * 16)
    assert len(scan(tmp_path)) == 1


def test_gate_blocks_only_serious_findings():
    vulns = [{"Severity": "LOW"}, {"Severity": "CRITICAL"}]
    report = {"SchemaVersion": 2, "Results": [{"Vulnerabilities": vulns}]}
    assert len(blocking(report)) == 1
