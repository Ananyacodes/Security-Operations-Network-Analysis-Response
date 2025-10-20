/*!
SONAR Engine - Rust Digital Forensics Library

High-performance digital forensics and security analysis engine providing:
- Advanced forensics analysis capabilities
- Cryptographic analysis and pattern detection  
- Comprehensive metadata extraction
- Digital signal processing for steganography detection
- Secure sandbox analysis environment
*/

pub mod forensics;
pub mod crypto;
pub mod metadata;
pub mod dsp;
pub mod sandbox;

// Re-export main types for easier access
pub use forensics::{ForensicsAnalyzer, ForensicsResult, EvidenceType, Artifact, TimelineEvent};
pub use crypto::{CryptoAnalyzer, CryptoAnalysisResult, HashAlgorithm, EncryptionStrength};
pub use metadata::{MetadataAnalyzer, MetadataResult, BasicMetadata, ExifData, DocumentProperties};
pub use dsp::{DSPAnalyzer, SignalAnalysisResult, SignalType, SignalAnomaly, StatisticalMetrics};
pub use sandbox::{SandboxAnalyzer, SandboxResult, ExecutionStatus, BehaviorAnalysis, RiskAssessment};

/// Main SONAR engine facade providing unified access to all analysis capabilities
pub struct SonarEngine {
    pub forensics: ForensicsAnalyzer,
    pub crypto: CryptoAnalyzer,
    pub metadata: MetadataAnalyzer,
    pub dsp: DSPAnalyzer,
    pub sandbox: SandboxAnalyzer,
}

impl SonarEngine {
    /// Create a new SONAR engine instance with default configuration
    pub fn new() -> Self {
        Self {
            forensics: ForensicsAnalyzer::new(),
            crypto: CryptoAnalyzer::new(),
            metadata: MetadataAnalyzer::new(),
            dsp: DSPAnalyzer::new(),
            sandbox: SandboxAnalyzer::new(),
        }
    }

    /// Get version information
    pub fn version() -> &'static str {
        env!("CARGO_PKG_VERSION")
    }

    /// Perform comprehensive analysis of a file
    pub fn analyze_file<P: AsRef<std::path::Path>>(&self, file_path: P) -> Result<ComprehensiveAnalysis, Box<dyn std::error::Error>> {
        let path = file_path.as_ref();
        
        // Perform all available analyses
        let forensics_result = self.forensics.analyze_path(path)?;
        let metadata_result = self.metadata.extract_metadata(path)?;
        
        // Crypto analysis on file content
        let file_content = std::fs::read(path)?;
        let crypto_result = self.crypto.analyze_crypto_data(&file_content)?;
        
        // DSP analysis for supported file types
        let dsp_result = if self.is_audio_file(path) || self.is_image_file(path) {
            Some(self.analyze_signal_data(&file_content, path)?)
        } else {
            None
        };

        Ok(ComprehensiveAnalysis {
            file_path: path.to_string_lossy().to_string(),
            forensics: forensics_result,
            metadata: metadata_result,
            crypto: crypto_result,
            signal_processing: dsp_result,
            analysis_timestamp: std::time::SystemTime::now(),
        })
    }

    /// Check if file is an audio file based on extension
    fn is_audio_file<P: AsRef<std::path::Path>>(&self, path: P) -> bool {
        if let Some(ext) = path.as_ref().extension() {
            matches!(ext.to_string_lossy().to_lowercase().as_str(), 
                "mp3" | "wav" | "flac" | "ogg" | "aac" | "m4a")
        } else {
            false
        }
    }

    /// Check if file is an image file based on extension
    fn is_image_file<P: AsRef<std::path::Path>>(&self, path: P) -> bool {
        if let Some(ext) = path.as_ref().extension() {
            matches!(ext.to_string_lossy().to_lowercase().as_str(), 
                "jpg" | "jpeg" | "png" | "gif" | "bmp" | "tiff" | "webp")
        } else {
            false
        }
    }

    /// Analyze signal data for audio/image files
    fn analyze_signal_data<P: AsRef<std::path::Path>>(&self, data: &[u8], path: P) -> Result<SignalAnalysisResult, Box<dyn std::error::Error>> {
        if self.is_audio_file(&path) {
            // Convert audio data to f64 samples (simplified)
            let samples: Vec<f64> = data.iter().map(|&b| (b as f64 - 128.0) / 128.0).collect();
            self.dsp.analyze_audio_signal(&samples)
        } else if self.is_image_file(&path) {
            // Analyze image data (assuming basic format for demo)
            let width = 100; // Placeholder - would be extracted from image header
            let height = data.len() / width;
            self.dsp.analyze_image_signal(data, width, height)
        } else {
            Err("Unsupported file type for signal analysis".into())
        }
    }
}

impl Default for SonarEngine {
    fn default() -> Self {
        Self::new()
    }
}

/// Comprehensive analysis result combining all analysis types
#[derive(Debug)]
pub struct ComprehensiveAnalysis {
    pub file_path: String,
    pub forensics: ForensicsResult,
    pub metadata: MetadataResult,
    pub crypto: CryptoAnalysisResult,
    pub signal_processing: Option<SignalAnalysisResult>,
    pub analysis_timestamp: std::time::SystemTime,
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_engine_creation() {
        let engine = SonarEngine::new();
        assert!(!SonarEngine::version().is_empty());
    }

    #[test]
    fn test_file_type_detection() {
        let engine = SonarEngine::new();
        assert!(engine.is_audio_file(std::path::Path::new("test.mp3")));
        assert!(engine.is_image_file(std::path::Path::new("test.jpg")));
        assert!(!engine.is_audio_file(std::path::Path::new("test.txt")));
    }
}t: u64, right: u64) -> u64 {
    left + right
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn it_works() {
        let result = add(2, 2);
        assert_eq!(result, 4);
    }
}
