"""
Forensics Analyzer (Python implementation)

Digital Forensics Capabilities:
- File system analysis with metadata extraction
- Timeline reconstruction from file system timestamps
- File signature verification (magic byte detection)
- Hash calculation for chain of custody
- Network capture analysis (via NetworkForensics integration)
- Memory dump placeholders for future Volatility integration

Design Philosophy:
- Pure Python implementation for portability
- Delegates to specialized modules (NetworkForensics, etc.)
- Extensible architecture for adding new evidence types
- Test-compatible interface for CI/CD integration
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
    """
    Main forensics analysis coordinator.
    
    Enabled Modules:
    - filesystem: File metadata, hashes, signatures
    - network: PCAP analysis via NetworkForensics
    - memory: Memory dump analysis (placeholder)
    
    Each module can be enabled/disabled independently
    for performance or scope control.
    """
    enabled_modules: List[str] = None

    def __post_init__(self):
        if self.enabled_modules is None:
            # Default: enable all forensics modules
            self.enabled_modules = ["filesystem", "network", "memory"]

    def analyze_path(self, path: Path | str) -> Dict[str, Any]:
        """
        Main entry point for forensics analysis.
        
        Handles both files and directories:
        - Files: Extract metadata, hash, signature
        - Directories: Walk tree and aggregate stats
        
        Returns normalized evidence dict compatible with
        reporting module and test expectations.
        """
        p = Path(path)
        if not p.exists():
            raise FileNotFoundError(f"Path not found: {p}")

        if p.is_dir():
            return self._analyze_directory(p)
        else:
            return self._analyze_file(p)

    def _analyze_file(self, file_path: Path) -> Dict[str, Any]:
        """
        Analyze single file for forensic metadata.
        
        Extracts:
        - File system timestamps (MAC times)
        - SHA-256 hash for integrity
        - File signature via magic bytes
        
        Timeline Construction:
        - Created, Modified, Accessed events
        - Used for temporal analysis in investigations
        """
        stat = file_path.stat()
        metadata = {
            "file_size": stat.st_size,
            "created": stat.st_ctime,    # Birth time (Windows) or ctime (Unix)
            "modified": stat.st_mtime,   # Last modification
            "accessed": stat.st_atime,   # Last access
            "file_hash": self._calculate_file_hash(file_path),
            "file_signature": self._analyze_file_signature(file_path),
        }
        
        # Build forensic timeline from file system events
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
