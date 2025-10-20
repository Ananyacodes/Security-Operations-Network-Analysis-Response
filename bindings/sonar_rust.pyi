"""
Type hints for SONAR Rust Engine

This file provides comprehensive type hints for Python IDEs when working
with the Rust engine bindings. It helps with code completion, type checking,
and documentation.
"""

from typing import Dict, Any, List, Optional, Union, Tuple
from typing_extensions import TypedDict, Literal

# Type aliases for common types
FilePathType = str
BytesDataType = bytes
TimestampType = float

# Evidence Types
EvidenceType = Literal["FileSystem", "Network", "Memory", "Registry", "Browser", "Mobile"]

# Signal Types  
SignalType = Literal["Audio", "Image", "Video", "Generic"]

# Analysis Depth
AnalysisDepth = Literal["Basic", "Standard", "Deep", "Extended"]

# Execution Status
ExecutionStatus = Literal["Success", "Crashed", "Timeout", "Blocked", "Failed"]

# Event Severity
EventSeverity = Literal["Info", "Low", "Medium", "High", "Critical"]

# File Access Types
FileAccessType = Literal["Read", "Write", "Create", "Delete", "Execute", "Modify"]

# Registry Operations
RegistryOperation = Literal["Create", "Read", "Write", "Delete"]

# Security Event Types
SecurityEventType = Literal[
    "SuspiciousApiCall", "AntiDebugDetection", "AntiVmDetection", 
    "CodeInjection", "ProcessHollowing", "Persistence", "DataExfiltration",
    "CryptographicActivity", "NetworkAnomalies"
]

# Hash Algorithms
HashAlgorithm = Literal["MD5", "SHA1", "SHA256", "SHA384", "SHA512", "Blake2b", "Blake2s"]

# Anomaly Severity
AnomalySeverity = Literal["Low", "Medium", "High", "Critical"]

# Structured type definitions
class BasicMetadata(TypedDict):
    file_size: int
    created: Optional[int]
    modified: Optional[int] 
    accessed: Optional[int]
    permissions: str
    file_hash: Optional[str]

class ExifData(TypedDict):
    camera_make: Optional[str]
    camera_model: Optional[str]
    date_taken: Optional[str]
    gps_coordinates: Optional[Tuple[float, float]]
    software_used: Optional[str]
    image_dimensions: Optional[Tuple[int, int]]
    exposure_settings: Dict[str, str]
    thumbnail_present: bool

class DocumentProperties(TypedDict):
    title: Optional[str]
    author: Optional[str]
    subject: Optional[str]
    keywords: Optional[str]
    creator: Optional[str]
    producer: Optional[str]
    creation_date: Optional[str]
    modification_date: Optional[str]
    page_count: Optional[int]
    word_count: Optional[int]
    revision_history: List[str]
    hidden_text: List[str]

class AudioMetadata(TypedDict):
    title: Optional[str]
    artist: Optional[str]
    album: Optional[str]
    genre: Optional[str]
    year: Optional[int]
    duration_seconds: Optional[int]
    bitrate: Optional[int]
    sample_rate: Optional[int]
    channels: Optional[int]
    codec: Optional[str]
    embedded_images: int

class VideoMetadata(TypedDict):
    title: Optional[str]
    duration_seconds: Optional[int]
    resolution: Optional[Tuple[int, int]]
    frame_rate: Optional[float]
    video_codec: Optional[str]
    audio_codec: Optional[str]
    creation_software: Optional[str]
    location: Optional[str]
    subtitle_tracks: List[str]
    chapter_count: Optional[int]

class StatisticalMetrics(TypedDict):
    mean: float
    variance: float
    standard_deviation: float
    skewness: float
    kurtosis: float
    entropy: float
    energy: float
    peak_signal_to_noise_ratio: Optional[float]

class FrequencyAnalysis(TypedDict):
    dominant_frequencies: List[float]
    spectral_centroid: float
    spectral_rolloff: float
    spectral_flux: float
    zero_crossing_rate: float
    frequency_bins: List[float]
    power_spectrum: List[float]

class SignalAnomaly(TypedDict):
    anomaly_type: str
    severity: AnomalySeverity
    location: Optional[str]
    description: str
    confidence: float

class ProcessInfo(TypedDict):
    pid: int
    name: str
    command_line: str
    parent_pid: Optional[int]
    creation_time: float
    exit_code: Optional[int]

class FileAccess(TypedDict):
    file_path: str
    access_type: FileAccessType
    timestamp: float
    success: bool

class RegistryChange(TypedDict):
    key_path: str
    value_name: Optional[str]
    operation: RegistryOperation
    old_value: Optional[str]
    new_value: Optional[str]
    timestamp: float

class ApiCall(TypedDict):
    dll_name: str
    function_name: str
    parameters: List[str]
    return_value: Optional[str]
    timestamp: float
    thread_id: int

class NetworkConnection(TypedDict):
    protocol: str
    local_address: str
    remote_address: str
    remote_port: int
    state: str
    established_time: float
    bytes_sent: int
    bytes_received: int

class DnsQuery(TypedDict):
    domain: str
    query_type: str
    resolved_ips: List[str]
    timestamp: float

class HttpRequest(TypedDict):
    method: str
    url: str
    headers: Dict[str, str]
    response_code: Optional[int]
    content_length: Optional[int]
    timestamp: float

class ResourceUsage(TypedDict):
    max_cpu_percent: float
    max_memory_mb: int
    disk_writes_mb: int
    network_io_mb: int
    file_operations: int
    thread_count: int
    handle_count: int

class SecurityEvent(TypedDict):
    event_type: SecurityEventType
    description: str
    severity: EventSeverity
    timestamp: float
    additional_data: Dict[str, str]

class BehaviorAnalysis(TypedDict):
    processes_created: List[ProcessInfo]
    files_accessed: List[FileAccess]
    registry_modifications: List[RegistryChange]
    dll_loads: List[str]
    mutex_creation: List[str]
    suspicious_behaviors: List[str]
    evasion_techniques: List[str]

class SystemInteractions(TypedDict):
    api_calls: List[ApiCall]
    service_interactions: List[str]
    driver_loads: List[str]
    privilege_escalations: List[str]
    cryptographic_operations: List[str]

class NetworkActivity(TypedDict):
    connections: List[NetworkConnection]
    dns_queries: List[DnsQuery]
    http_requests: List[HttpRequest]
    data_transferred: int
    suspicious_domains: List[str]

class RiskAssessment(TypedDict):
    overall_risk_score: float
    malware_probability: float
    categories: List[str]
    indicators_of_compromise: List[str]
    mitigation_recommendations: List[str]

class SandboxConfig(TypedDict):
    timeout_seconds: int
    enable_network: bool
    snapshot_name: Optional[str]
    analysis_depth: AnalysisDepth
    monitor_apis: bool
    monitor_files: bool
    monitor_registry: bool
    monitor_network: bool

# Main result types
class ForensicsResult(TypedDict):
    evidence_type: EvidenceType
    artifacts: List[Dict[str, Any]]
    timeline: List[Dict[str, Any]]
    metadata: Dict[str, str]

class CryptoAnalysisResult(TypedDict):
    algorithm_detected: Optional[str]
    key_strength: Optional[int]
    vulnerabilities: List[str]
    entropy_score: float
    metadata: Dict[str, str]

class MetadataResult(TypedDict):
    file_path: str
    file_type: str
    basic_metadata: BasicMetadata
    extended_metadata: Dict[str, str]
    exif_data: Optional[ExifData]
    document_properties: Optional[DocumentProperties]
    audio_metadata: Optional[AudioMetadata]
    video_metadata: Optional[VideoMetadata]
    security_flags: List[str]
    anomalies: List[str]

class SignalAnalysisResult(TypedDict):
    signal_type: SignalType
    analysis_methods: List[str]
    anomalies: List[SignalAnomaly]
    statistical_metrics: StatisticalMetrics
    frequency_analysis: Optional[FrequencyAnalysis]
    steganography_indicators: List[str]
    confidence_score: float

class SandboxResult(TypedDict):
    execution_id: str
    file_analyzed: str
    execution_status: ExecutionStatus
    runtime_duration: float
    behavior_analysis: BehaviorAnalysis
    system_interactions: SystemInteractions
    network_activity: NetworkActivity
    resource_usage: ResourceUsage
    security_events: List[SecurityEvent]
    artifacts_created: List[str]
    risk_assessment: RiskAssessment

class ComprehensiveAnalysis(TypedDict):
    file_path: str
    forensics: ForensicsResult
    metadata: MetadataResult
    crypto: CryptoAnalysisResult
    signal_processing: Optional[SignalAnalysisResult]
    analysis_timestamp: float

# Function signatures for the Rust engine interface
def analyze_file_forensics(file_path: FilePathType) -> ForensicsResult: ...

def analyze_crypto_data(data: BytesDataType) -> CryptoAnalysisResult: ...

def extract_metadata(file_path: FilePathType) -> MetadataResult: ...

def analyze_signal(data: BytesDataType, signal_type: SignalType = "Generic") -> SignalAnalysisResult: ...

def sandbox_analyze(file_path: FilePathType, config: Optional[SandboxConfig] = None) -> SandboxResult: ...

def is_rust_engine_available() -> bool: ...

def get_engine_info() -> Dict[str, Any]: ...

# Rust engine interface class
class RustEngineInterface:
    initialized: bool
    
    def __init__(self) -> None: ...
    
    def analyze_file_forensics(self, file_path: FilePathType) -> ForensicsResult: ...
    
    def analyze_crypto_data(self, data: BytesDataType) -> CryptoAnalysisResult: ...
    
    def extract_metadata(self, file_path: FilePathType) -> MetadataResult: ...
    
    def analyze_signal(self, data: BytesDataType, signal_type: SignalType) -> SignalAnalysisResult: ...
    
    def sandbox_analyze(self, file_path: FilePathType, config: SandboxConfig) -> SandboxResult: ...

# Global instance
rust_engine: RustEngineInterface