"""
Forensics Analyzer (Python implementation)

Provides basic filesystem forensics plus helpers required by the test suite:
- analyze_path: analyze file or directory metadata and simple artifacts
- _calculate_file_hash: SHA-256 hash
- _analyze_file_signature: simple magic byte detection (PNG, JPG, GIF, PDF)
- extract_deleted_files: placeholder returning list
- analyze_network_capture: delegates to NetworkForensics with safe fallback
- analyze_memory_dump: placeholder
"""

from __future__ import annotations

import hashlib
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional

from .network_forensics import NetworkForensics


@dataclass
class ForensicsAnalyzer:
    enabled_modules: List[str] = None

    def __post_init__(self):
        if self.enabled_modules is None:
            self.enabled_modules = ["filesystem", "network", "memory"]

    def analyze_path(self, path: Path | str) -> Dict[str, Any]:
        """Analyze a file or directory and return a normalized result dict."""
        p = Path(path)
        if not p.exists():
            raise FileNotFoundError(f"Path not found: {p}")

        if p.is_dir():
            return self._analyze_directory(p)
        else:
            return self._analyze_file(p)

    def _analyze_file(self, file_path: Path) -> Dict[str, Any]:
        stat = file_path.stat()
        metadata = {
            "file_size": stat.st_size,
            "created": stat.st_ctime,
            "modified": stat.st_mtime,
            "accessed": stat.st_atime,
            "file_hash": self._calculate_file_hash(file_path),
            "file_signature": self._analyze_file_signature(file_path),
        }
        # Minimal artifacts/timeline placeholders
        artifacts: List[Dict[str, Any]] = []
        timeline: List[Dict[str, Any]] = [
            {"event": "created", "timestamp": stat.st_ctime},
            {"event": "modified", "timestamp": stat.st_mtime},
            {"event": "accessed", "timestamp": stat.st_atime},
        ]

        return {
            "evidence_type": "FileSystem",
            "artifacts": artifacts,
            "timeline": timeline,
            "metadata": metadata,
        }

    def _analyze_directory(self, dir_path: Path) -> Dict[str, Any]:
        total_files = 0
        total_size = 0
        for root, _, files in os.walk(dir_path):
            for name in files:
                total_files += 1
                try:
                    total_size += (Path(root) / name).stat().st_size
                except Exception:
                    pass
        metadata = {
            "total_files": total_files,
            "total_size": total_size,
            "path": str(dir_path),
        }
        return {
            "evidence_type": "FileSystem",
            "directory_analysis": True,
            "artifacts": [],
            "timeline": [],
            "metadata": metadata,
        }

    def _calculate_file_hash(self, file_path: Path) -> str:
        """Calculate SHA-256 hash of a file."""
        h = hashlib.sha256()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)
        return h.hexdigest()

    def _analyze_file_signature(self, file_path: Path) -> Optional[str]:
        """Identify simple file signature by magic bytes."""
        signatures = [
            (b"\x89PNG\r\n\x1a\n", 8, "PNG"),
            (b"\xFF\xD8\xFF", 3, "JPG"),
            (b"GIF87a", 6, "GIF"),
            (b"GIF89a", 6, "GIF"),
            (b"%PDF-", 5, "PDF"),
        ]
        with open(file_path, "rb") as f:
            header = f.read(16)
        for magic, length, label in signatures:
            if header.startswith(magic[:length]):
                return label
        return None

    def extract_deleted_files(self, path: Path | str) -> List[str]:
        """Placeholder for deleted file extraction; returns empty list."""
        return []

    def analyze_network_capture(self, pcap_path: Path | str) -> Dict[str, Any]:
        """Analyze a PCAP using NetworkForensics; always return a dict with evidence_type."""
        analyzer = NetworkForensics()
        try:
            analysis = analyzer.analyze(Path(pcap_path))
        except Exception as e:
            # Return minimal structure if parsing fails (e.g., engines unavailable)
            return {"evidence_type": "Network", "error": str(e)}
        # Wrap or enrich as needed
        return {"evidence_type": "Network", "analysis": analysis}

    def analyze_memory_dump(self, dump_path: Path | str) -> Dict[str, Any]:
        """Placeholder memory dump analysis; returns minimal structure."""
        p = Path(dump_path)
        size = p.stat().st_size if p.exists() else 0
        return {
            "evidence_type": "Memory",
            "metadata": {"file_size": size, "path": str(p)},
            "artifacts": [],
            "timeline": [],
        }
