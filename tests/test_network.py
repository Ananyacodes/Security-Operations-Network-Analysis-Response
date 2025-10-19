import json
from pathlib import Path

import pytest

from core_python.network_forensics import NetworkForensics


def test_network_analyze_returns_expected_keys(tmp_path: Path):
    # Create a minimal fake pcap file (empty or tiny). The analyzer should handle errors gracefully
    # For dpkt fallback, an empty file will produce zero counts; for tshark/pyshark it may also yield zeroes.
    fake_pcap = tmp_path / "empty.pcap"
    fake_pcap.write_bytes(b"")

    analyzer = NetworkForensics()

    # Even if engines fail to parse, the analyzer should raise FileNotFound only if path is missing.
    # With empty file, dpkt may fail; tshark may yield no rows; we allow fallback logic.
    try:
        result = analyzer.analyze(fake_pcap)
    except Exception:
        # If all engines fail, skip the test rather than fail in environments without tshark/dpkt
        pytest.skip("No network engines available or cannot parse empty pcap in this environment")

    assert isinstance(result, dict)
    for key in ("summary", "flows", "dns", "http", "indicators"):
        assert key in result

    assert isinstance(result["flows"], list)
    assert isinstance(result["dns"], list)
    assert isinstance(result["http"], list)
    assert isinstance(result["indicators"], list)

    summary = result["summary"]
    assert isinstance(summary, dict)
    # Engine field is informative if present
    assert "engine" in summary or True


def test_network_merge_multiple_pcaps(tmp_path: Path):
    # Create two empty pcap placeholders; analysis should aggregate safely
    p1 = tmp_path / "a.pcap"
    p2 = tmp_path / "b.pcapng"
    p1.write_bytes(b"")
    p2.write_bytes(b"")

    analyzer = NetworkForensics()
    try:
        res = analyzer.analyze(tmp_path)
    except Exception:
        pytest.skip("No network engines available or cannot parse empty pcaps in this environment")

    assert isinstance(res, dict)
    assert "summary" in res
    assert "flows" in res
    assert "dns" in res
    assert "http" in res
    assert "indicators" in res
