"""
Network Forensics Module
Adds Wireshark/Tshark-powered PCAP analysis with pure-Python fallbacks.

Primary path:
- Use tshark (Wireshark CLI) via pyshark if available for rich protocol dissection
Fallbacks:
- Use tshark directly via subprocess to extract flows and DNS/HTTP summaries
- Use dpkt to parse pcap files when tshark is unavailable

Returns a normalized dict with keys:
- summary: dict with counts and high-level stats
- flows: list of flow dicts {src, dst, sport, dport, proto, packets, bytes}
- dns: list of queries/responses
- http: list of requests/responses (basic)
- indicators: list of suspicious indicators (strings)
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional
import json
import shutil
import subprocess
import sys


class NetworkForensics:
    def __init__(self):
        # Detect tool availability
        self.tshark_path = shutil.which("tshark")
        try:
            import pyshark  # type: ignore

            self._pyshark_available = True
        except Exception:
            self._pyshark_available = False

        try:
            import dpkt  # type: ignore

            self._dpkt_available = True
        except Exception:
            self._dpkt_available = False

    def analyze(self, input_path: Path) -> Dict[str, Any]:
        input_path = Path(input_path)
        if input_path.is_dir():
            # For a directory, locate pcap/pcapng files and aggregate
            pcaps = list(self._iter_pcaps(input_path))
            combined: Dict[str, Any] = {
                "summary": {"files": len(pcaps)},
                "flows": [],
                "dns": [],
                "http": [],
                "indicators": [],
            }
            for p in pcaps:
                res = self._analyze_single_pcap(p)
                self._merge_results(combined, res)
            combined["summary"]["total_flows"] = len(combined["flows"])
            combined["summary"]["total_dns"] = len(combined["dns"])
            combined["summary"]["total_http"] = len(combined["http"])
            return combined
        else:
            return self._analyze_single_pcap(input_path)

    def _analyze_single_pcap(self, pcap_path: Path) -> Dict[str, Any]:
        if not pcap_path.exists():
            raise FileNotFoundError(f"PCAP not found: {pcap_path}")

        # Prefer pyshark if tshark is present; else try tshark subprocess; else dpkt
        if self._pyshark_available and self.tshark_path:
            try:
                return self._analyze_with_pyshark(pcap_path)
            except Exception as e:
                return self._safe_error(e, fallback=self._analyze_with_tshark_or_dpkt, args=(pcap_path,))
        else:
            return self._analyze_with_tshark_or_dpkt(pcap_path)

    def _analyze_with_tshark_or_dpkt(self, pcap_path: Path) -> Dict[str, Any]:
        if self.tshark_path:
            try:
                return self._analyze_with_tshark_subprocess(pcap_path)
            except Exception as e:
                # Fall back to dpkt if available
                if self._dpkt_available:
                    return self._safe_error(e, fallback=self._analyze_with_dpkt, args=(pcap_path,))
                raise
        else:
            if self._dpkt_available:
                return self._analyze_with_dpkt(pcap_path)
            raise RuntimeError(
                "Neither tshark nor dpkt available. Install Wireshark (tshark) or 'pip install dpkt'."
            )

    def _analyze_with_pyshark(self, pcap_path: Path) -> Dict[str, Any]:
        import pyshark  # type: ignore

        cap = pyshark.FileCapture(str(pcap_path), keep_packets=False)
        flows: Dict[str, Dict[str, Any]] = {}
        dns_list: List[Dict[str, Any]] = []
        http_list: List[Dict[str, Any]] = []
        indicators: List[str] = []
        packets = 0

        try:
            for pkt in cap:
                packets += 1
                proto = getattr(pkt.highest_layer, "lower", lambda: "")( ).lower() if hasattr(pkt, "highest_layer") else ""
                src = getattr(getattr(pkt, "ip", None), "src", None) or getattr(getattr(pkt, "ipv6", None), "src", None)
                dst = getattr(getattr(pkt, "ip", None), "dst", None) or getattr(getattr(pkt, "ipv6", None), "dst", None)
                sport = getattr(getattr(pkt, "tcp", None), "srcport", None) or getattr(getattr(pkt, "udp", None), "srcport", None)
                dport = getattr(getattr(pkt, "tcp", None), "dstport", None) or getattr(getattr(pkt, "udp", None), "dstport", None)

                key = f"{src}:{sport}-{dst}:{dport}-{proto}"
                if src and dst:
                    flow = flows.setdefault(
                        key,
                        {
                            "src": src,
                            "dst": dst,
                            "sport": sport,
                            "dport": dport,
                            "proto": proto,
                            "packets": 0,
                            "bytes": 0,
                        },
                    )
                    flow["packets"] += 1
                    try:
                        flow["bytes"] += int(getattr(pkt.frame_info, "len", 0))
                    except Exception:
                        pass

                # DNS
                if hasattr(pkt, "dns"):
                    qname = getattr(pkt.dns, "qry_name", None)
                    rcode = getattr(pkt.dns, "flags_rcode", None)
                    if qname:
                        dns_list.append({"query": str(qname), "rcode": str(rcode) if rcode else None})
                        if any(susp in str(qname).lower() for susp in [".onion", "bit.ly", "shorturl"]):
                            indicators.append(f"Suspicious DNS query: {qname}")

                # HTTP
                if hasattr(pkt, "http"):
                    host = getattr(pkt.http, "host", None)
                    uri = getattr(pkt.http, "request_uri", None)
                    method = getattr(pkt.http, "request_method", None)
                    if host or uri or method:
                        http_list.append(
                            {
                                "method": str(method) if method else None,
                                "host": str(host) if host else None,
                                "uri": str(uri) if uri else None,
                            }
                        )
                        if host and any(bad in str(host).lower() for bad in ["pastebin", "mega.nz", "iplogger"]):
                            indicators.append(f"HTTP host indicator: {host}")
        finally:
            cap.close()

        return {
            "summary": {
                "file": str(pcap_path),
                "packets": packets,
                "flows": len(flows),
                "dns_queries": len(dns_list),
                "http_messages": len(http_list),
                "engine": "pyshark+tshark",
            },
            "flows": list(flows.values()),
            "dns": dns_list,
            "http": http_list,
            "indicators": indicators,
        }

    def _analyze_with_tshark_subprocess(self, pcap_path: Path) -> Dict[str, Any]:
        # Minimal extraction of flows and dns/http using tshark fields
        def run_tshark(fields: List[str], display_filter: Optional[str] = None) -> List[Dict[str, str]]:
            cmd = [self.tshark_path, "-r", str(pcap_path), "-T", "fields"]
            for f in fields:
                cmd.extend(["-e", f])
            if display_filter:
                cmd.extend(["-Y", display_filter])
            cmd.extend(["-E", "header=y", "-E", "separator=,", "-E", "quote=d"])
            res = subprocess.run(cmd, capture_output=True, text=True, check=False)
            lines = res.stdout.strip().splitlines()
            if not lines:
                return []
            headers = [h.strip() for h in lines[0].split(",")]
            rows: List[Dict[str, str]] = []
            for line in lines[1:]:
                parts = self._csv_safe_split(line)
                row = {h: (parts[i] if i < len(parts) else "") for i, h in enumerate(headers)}
                rows.append(row)
            return rows

        # Flows from ip.src, ip.dst, tcp/udp ports
        flow_rows = run_tshark(
            ["frame.len", "ip.src", "ip.dst", "ipv6.src", "ipv6.dst", "tcp.srcport", "tcp.dstport", "udp.srcport", "udp.dstport", "_ws.col.Protocol"],
        )
        flow_map: Dict[str, Dict[str, Any]] = {}
        packets = 0
        for r in flow_rows:
            packets += 1
            src = r.get("ip.src") or r.get("ipv6.src")
            dst = r.get("ip.dst") or r.get("ipv6.dst")
            sport = r.get("tcp.srcport") or r.get("udp.srcport")
            dport = r.get("tcp.dstport") or r.get("udp.dstport")
            proto = (r.get("_ws.col.Protocol") or "").lower()
            key = f"{src}:{sport}-{dst}:{dport}-{proto}"
            if src and dst:
                flow = flow_map.setdefault(
                    key,
                    {"src": src, "dst": dst, "sport": sport, "dport": dport, "proto": proto, "packets": 0, "bytes": 0},
                )
                flow["packets"] += 1
                try:
                    flow["bytes"] += int(r.get("frame.len") or 0)
                except Exception:
                    pass

        # DNS queries
        dns_rows = run_tshark(["dns.qry.name", "dns.flags.rcode"], display_filter="dns")
        dns_list = []
        indicators: List[str] = []
        for r in dns_rows:
            qname = r.get("dns.qry.name")
            rcode = r.get("dns.flags.rcode")
            if qname:
                dns_list.append({"query": qname, "rcode": rcode})
                if any(susp in qname.lower() for susp in [".onion", "bit.ly", "shorturl"]):
                    indicators.append(f"Suspicious DNS query: {qname}")

        # HTTP requests
        http_rows = run_tshark(["http.request.method", "http.host", "http.request.uri"], display_filter="http")
        http_list = []
        for r in http_rows:
            method = r.get("http.request.method")
            host = r.get("http.host")
            uri = r.get("http.request.uri")
            if method or host or uri:
                http_list.append({"method": method, "host": host, "uri": uri})
                if host and any(bad in host.lower() for bad in ["pastebin", "mega.nz", "iplogger"]):
                    indicators.append(f"HTTP host indicator: {host}")

        return {
            "summary": {
                "file": str(pcap_path),
                "packets": packets,
                "flows": len(flow_map),
                "dns_queries": len(dns_list),
                "http_messages": len(http_list),
                "engine": "tshark",
            },
            "flows": list(flow_map.values()),
            "dns": dns_list,
            "http": http_list,
            "indicators": indicators,
        }

    def _analyze_with_dpkt(self, pcap_path: Path) -> Dict[str, Any]:
        import dpkt  # type: ignore
        import socket

        flows: Dict[str, Dict[str, Any]] = {}
        dns_list: List[Dict[str, Any]] = []
        http_list: List[Dict[str, Any]] = []
        indicators: List[str] = []
        packets = 0

        with open(pcap_path, "rb") as f:
            pcap = dpkt.pcap.Reader(f)
            for ts, buf in pcap:
                packets += 1
                try:
                    eth = dpkt.ethernet.Ethernet(buf)
                    ip = eth.data
                    src = None
                    dst = None
                    proto = ""
                    sport = None
                    dport = None

                    if isinstance(ip, dpkt.ip.IP):
                        src = socket.inet_ntoa(ip.src)
                        dst = socket.inet_ntoa(ip.dst)
                        if isinstance(ip.data, dpkt.tcp.TCP):
                            tcp = ip.data
                            proto = "tcp"
                            sport = tcp.sport
                            dport = tcp.dport
                            # rudimentary HTTP detection
                            if tcp.dport == 80 or tcp.sport == 80:
                                try:
                                    http = dpkt.http.Request(tcp.data)
                                    http_list.append({"method": http.method, "host": http.headers.get("host"), "uri": http.uri})
                                except Exception:
                                    pass
                        elif isinstance(ip.data, dpkt.udp.UDP):
                            udp = ip.data
                            proto = "udp"
                            sport = udp.sport
                            dport = udp.dport
                            # rudimentary DNS detection
                            if udp.dport == 53 or udp.sport == 53:
                                try:
                                    dns = dpkt.dns.DNS(udp.data)
                                    if dns.qr == dpkt.dns.DNS_Q and dns.qd:
                                        for q in dns.qd:
                                            qname = q.name
                                            dns_list.append({"query": qname, "rcode": None})
                                            if any(susp in qname.lower() for susp in [".onion", "bit.ly", "shorturl"]):
                                                indicators.append(f"Suspicious DNS query: {qname}")
                                except Exception:
                                    pass

                    key = f"{src}:{sport}-{dst}:{dport}-{proto}"
                    if src and dst:
                        flow = flows.setdefault(
                            key,
                            {
                                "src": src,
                                "dst": dst,
                                "sport": sport,
                                "dport": dport,
                                "proto": proto,
                                "packets": 0,
                                "bytes": 0,
                            },
                        )
                        flow["packets"] += 1
                        flow["bytes"] += len(buf)
                except Exception:
                    # Ignore malformed packets
                    continue

        return {
            "summary": {
                "file": str(pcap_path),
                "packets": packets,
                "flows": len(flows),
                "dns_queries": len(dns_list),
                "http_messages": len(http_list),
                "engine": "dpkt",
            },
            "flows": list(flows.values()),
            "dns": dns_list,
            "http": http_list,
            "indicators": indicators,
        }

    def _iter_pcaps(self, root: Path):
        for ext in ("*.pcap", "*.pcapng", "*.cap"):
            yield from root.rglob(ext)

    def _merge_results(self, base: Dict[str, Any], other: Dict[str, Any]):
        base["flows"].extend(other.get("flows", []))
        base["dns"].extend(other.get("dns", []))
        base["http"].extend(other.get("http", []))
        base["indicators"].extend(other.get("indicators", []))
        s = base.setdefault("summary", {})
        so = other.get("summary", {})
        for k in ["packets", "flows", "dns_queries", "http_messages"]:
            s[k] = s.get(k, 0) + int(so.get(k, 0) or 0)

    def _csv_safe_split(self, line: str) -> List[str]:
        # Very small CSV splitter for tshark output with quotes
        out: List[str] = []
        cur = []
        in_quotes = False
        for ch in line:
            if ch == '"':
                in_quotes = not in_quotes
                continue
            if ch == ',' and not in_quotes:
                out.append("".join(cur))
                cur = []
            else:
                cur.append(ch)
        out.append("".join(cur))
        return out

    def _safe_error(self, err: Exception, fallback, args: tuple):
        # Log the error to indicators and continue with fallback
        try:
            res = fallback(*args)
            res.setdefault("indicators", []).append(f"Engine fallback due to error: {err}")
            return res
        except Exception:
            raise
