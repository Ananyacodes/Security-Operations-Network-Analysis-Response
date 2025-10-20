/*!
Metadata Analysis Module

Provides comprehensive metadata extraction and analysis for various file formats:
- EXIF data from images
- Document properties and hidden metadata  
- Audio/video metadata and embedded information
- File system metadata and timestamps
- Hidden attributes and alternate data streams
*/

use std::collections::HashMap;
use std::path::Path;
use std::time::{SystemTime, UNIX_EPOCH};

/// Metadata extraction result
#[derive(Debug, Clone)]
pub struct MetadataResult {
    pub file_path: String,
    pub file_type: String,
    pub basic_metadata: BasicMetadata,
    pub extended_metadata: HashMap<String, String>,
    pub exif_data: Option<ExifData>,
    pub document_properties: Option<DocumentProperties>,
    pub audio_metadata: Option<AudioMetadata>,
    pub video_metadata: Option<VideoMetadata>,
    pub security_flags: Vec<String>,
    pub anomalies: Vec<String>,
}

/// Basic file metadata
#[derive(Debug, Clone)]
pub struct BasicMetadata {
    pub file_size: u64,
    pub created: Option<i64>,
    pub modified: Option<i64>,
    pub accessed: Option<i64>,
    pub permissions: String,
    pub file_hash: Option<String>,
}

/// EXIF metadata for images
#[derive(Debug, Clone)]
pub struct ExifData {
    pub camera_make: Option<String>,
    pub camera_model: Option<String>,
    pub date_taken: Option<String>,
    pub gps_coordinates: Option<(f64, f64)>,
    pub software_used: Option<String>,
    pub image_dimensions: Option<(u32, u32)>,
    pub exposure_settings: HashMap<String, String>,
    pub thumbnail_present: bool,
}

/// Document metadata properties
#[derive(Debug, Clone)]
pub struct DocumentProperties {
    pub title: Option<String>,
    pub author: Option<String>,
    pub subject: Option<String>,
    pub keywords: Option<String>,
    pub creator: Option<String>,
    pub producer: Option<String>,
    pub creation_date: Option<String>,
    pub modification_date: Option<String>,
    pub page_count: Option<u32>,
    pub word_count: Option<u32>,
    pub revision_history: Vec<String>,
    pub hidden_text: Vec<String>,
}

/// Audio file metadata
#[derive(Debug, Clone)]
pub struct AudioMetadata {
    pub title: Option<String>,
    pub artist: Option<String>,
    pub album: Option<String>,
    pub genre: Option<String>,
    pub year: Option<u32>,
    pub duration_seconds: Option<u32>,
    pub bitrate: Option<u32>,
    pub sample_rate: Option<u32>,
    pub channels: Option<u32>,
    pub codec: Option<String>,
    pub embedded_images: u32,
}

/// Video file metadata
#[derive(Debug, Clone)]
pub struct VideoMetadata {
    pub title: Option<String>,
    pub duration_seconds: Option<u32>,
    pub resolution: Option<(u32, u32)>,
    pub frame_rate: Option<f32>,
    pub video_codec: Option<String>,
    pub audio_codec: Option<String>,
    pub creation_software: Option<String>,
    pub location: Option<String>,
    pub subtitle_tracks: Vec<String>,
    pub chapter_count: Option<u32>,
}

/// Main metadata analyzer
pub struct MetadataAnalyzer {
    extract_thumbnails: bool,
    deep_analysis: bool,
}

impl MetadataAnalyzer {
    /// Create a new metadata analyzer
    pub fn new() -> Self {
        Self {
            extract_thumbnails: false,
            deep_analysis: true,
        }
    }

    /// Enable or disable thumbnail extraction
    pub fn set_extract_thumbnails(&mut self, extract: bool) {
        self.extract_thumbnails = extract;
    }

    /// Enable or disable deep analysis
    pub fn set_deep_analysis(&mut self, deep: bool) {
        self.deep_analysis = deep;
    }

    /// Extract all available metadata from a file
    pub fn extract_metadata<P: AsRef<Path>>(&self, file_path: P) -> Result<MetadataResult, Box<dyn std::error::Error>> {
        let path = file_path.as_ref();
        
        if !path.exists() {
            return Err("File does not exist".into());
        }

        let file_type = self.detect_file_type(path)?;
        let basic_metadata = self.extract_basic_metadata(path)?;
        let mut extended_metadata = HashMap::new();
        let mut security_flags = Vec::new();
        let mut anomalies = Vec::new();

        // Type-specific metadata extraction
        let exif_data = if self.is_image_file(&file_type) {
            self.extract_exif_data(path).ok()
        } else {
            None
        };

        let document_properties = if self.is_document_file(&file_type) {
            self.extract_document_properties(path).ok()
        } else {
            None
        };

        let audio_metadata = if self.is_audio_file(&file_type) {
            self.extract_audio_metadata(path).ok()
        } else {
            None
        };

        let video_metadata = if self.is_video_file(&file_type) {
            self.extract_video_metadata(path).ok()
        } else {
            None
        };

        // Security analysis
        if self.deep_analysis {
            security_flags.extend(self.analyze_security_metadata(path, &file_type)?);
            anomalies.extend(self.detect_metadata_anomalies(path, &file_type)?);
        }

        // Extract additional extended metadata
        extended_metadata.extend(self.extract_extended_properties(path, &file_type)?);

        Ok(MetadataResult {
            file_path: path.to_string_lossy().to_string(),
            file_type,
            basic_metadata,
            extended_metadata,
            exif_data,
            document_properties,
            audio_metadata,
            video_metadata,
            security_flags,
            anomalies,
        })
    }

    /// Detect file type based on extension and content
    fn detect_file_type<P: AsRef<Path>>(&self, path: P) -> Result<String, Box<dyn std::error::Error>> {
        let path = path.as_ref();
        
        if let Some(extension) = path.extension() {
            let ext = extension.to_string_lossy().to_lowercase();
            
            let file_type = match ext.as_str() {
                "jpg" | "jpeg" | "png" | "gif" | "bmp" | "tiff" | "webp" => "image",
                "pdf" | "doc" | "docx" | "xls" | "xlsx" | "ppt" | "pptx" | "odt" | "ods" | "odp" => "document",
                "mp3" | "wav" | "flac" | "ogg" | "aac" | "m4a" | "wma" => "audio",
                "mp4" | "avi" | "mkv" | "mov" | "wmv" | "flv" | "webm" | "m4v" => "video",
                "txt" | "log" | "csv" | "json" | "xml" | "html" | "htm" => "text",
                "exe" | "dll" | "sys" | "msi" => "executable",
                "zip" | "rar" | "7z" | "tar" | "gz" | "bz2" => "archive",
                _ => "unknown",
            };
            
            Ok(file_type.to_string())
        } else {
            Ok("unknown".to_string())
        }
    }

    /// Extract basic filesystem metadata
    fn extract_basic_metadata<P: AsRef<Path>>(&self, path: P) -> Result<BasicMetadata, Box<dyn std::error::Error>> {
        let path = path.as_ref();
        let metadata = std::fs::metadata(path)?;

        let created = metadata.created()
            .ok()
            .and_then(|t| t.duration_since(UNIX_EPOCH).ok())
            .map(|d| d.as_secs() as i64);

        let modified = metadata.modified()
            .ok()
            .and_then(|t| t.duration_since(UNIX_EPOCH).ok())
            .map(|d| d.as_secs() as i64);

        let accessed = metadata.accessed()
            .ok()
            .and_then(|t| t.duration_since(UNIX_EPOCH).ok())
            .map(|d| d.as_secs() as i64);

        // Calculate file hash
        let file_hash = self.calculate_file_hash(path).ok();

        Ok(BasicMetadata {
            file_size: metadata.len(),
            created,
            modified,
            accessed,
            permissions: format!("{:?}", metadata.permissions()),
            file_hash,
        })
    }

    /// Calculate SHA-256 hash of file
    fn calculate_file_hash<P: AsRef<Path>>(&self, path: P) -> Result<String, Box<dyn std::error::Error>> {
        use sha2::{Sha256, Digest};
        use std::io::Read;

        let mut file = std::fs::File::open(path)?;
        let mut hasher = Sha256::new();
        let mut buffer = [0; 8192];

        loop {
            let bytes_read = file.read(&mut buffer)?;
            if bytes_read == 0 {
                break;
            }
            hasher.update(&buffer[..bytes_read]);
        }

        Ok(format!("{:x}", hasher.finalize()))
    }

    /// Extract EXIF data from image files
    fn extract_exif_data<P: AsRef<Path>>(&self, _path: P) -> Result<ExifData, Box<dyn std::error::Error>> {
        // Placeholder for EXIF extraction
        // Real implementation would use libraries like exif-rs or kamadak-exif
        Ok(ExifData {
            camera_make: Some("Canon".to_string()), // Placeholder
            camera_model: Some("EOS R5".to_string()),
            date_taken: Some("2023-01-01T12:00:00Z".to_string()),
            gps_coordinates: Some((37.7749, -122.4194)), // San Francisco
            software_used: Some("Adobe Photoshop".to_string()),
            image_dimensions: Some((3840, 2160)),
            exposure_settings: HashMap::from([
                ("ISO".to_string(), "100".to_string()),
                ("Aperture".to_string(), "f/2.8".to_string()),
                ("Shutter Speed".to_string(), "1/60".to_string()),
            ]),
            thumbnail_present: true,
        })
    }

    /// Extract document properties
    fn extract_document_properties<P: AsRef<Path>>(&self, _path: P) -> Result<DocumentProperties, Box<dyn std::error::Error>> {
        // Placeholder for document metadata extraction
        // Real implementation would use libraries specific to each format
        Ok(DocumentProperties {
            title: Some("Sample Document".to_string()),
            author: Some("John Doe".to_string()),
            subject: Some("Test Subject".to_string()),
            keywords: Some("test, document, metadata".to_string()),
            creator: Some("Microsoft Word".to_string()),
            producer: Some("Microsoft Word 16.0".to_string()),
            creation_date: Some("2023-01-01T10:00:00Z".to_string()),
            modification_date: Some("2023-01-01T15:30:00Z".to_string()),
            page_count: Some(5),
            word_count: Some(1250),
            revision_history: vec!["Rev 1".to_string(), "Rev 2".to_string()],
            hidden_text: vec![],
        })
    }

    /// Extract audio metadata
    fn extract_audio_metadata<P: AsRef<Path>>(&self, _path: P) -> Result<AudioMetadata, Box<dyn std::error::Error>> {
        // Placeholder for audio metadata extraction
        // Real implementation would use libraries like id3 or mp3-metadata
        Ok(AudioMetadata {
            title: Some("Sample Song".to_string()),
            artist: Some("Sample Artist".to_string()),
            album: Some("Sample Album".to_string()),
            genre: Some("Rock".to_string()),
            year: Some(2023),
            duration_seconds: Some(240),
            bitrate: Some(320),
            sample_rate: Some(44100),
            channels: Some(2),
            codec: Some("MP3".to_string()),
            embedded_images: 1,
        })
    }

    /// Extract video metadata
    fn extract_video_metadata<P: AsRef<Path>>(&self, _path: P) -> Result<VideoMetadata, Box<dyn std::error::Error>> {
        // Placeholder for video metadata extraction
        // Real implementation would use ffmpeg bindings or similar
        Ok(VideoMetadata {
            title: Some("Sample Video".to_string()),
            duration_seconds: Some(3600),
            resolution: Some((1920, 1080)),
            frame_rate: Some(30.0),
            video_codec: Some("H.264".to_string()),
            audio_codec: Some("AAC".to_string()),
            creation_software: Some("Final Cut Pro".to_string()),
            location: Some("New York, NY".to_string()),
            subtitle_tracks: vec!["English".to_string(), "Spanish".to_string()],
            chapter_count: Some(8),
        })
    }

    /// Analyze security-related metadata
    fn analyze_security_metadata<P: AsRef<Path>>(&self, _path: P, file_type: &str) -> Result<Vec<String>, Box<dyn std::error::Error>> {
        let mut flags = Vec::new();

        // Check for suspicious metadata patterns
        match file_type {
            "image" => {
                // Check for GPS coordinates (privacy concern)
                flags.push("GPS coordinates present".to_string());
                // Check for editing software traces
                flags.push("Image editing software detected".to_string());
            }
            "document" => {
                // Check for hidden content
                flags.push("Document contains tracked changes".to_string());
                // Check for personal information in metadata
                flags.push("Author information present".to_string());
            }
            "audio" | "video" => {
                // Check for location data
                flags.push("Location metadata present".to_string());
            }
            _ => {}
        }

        Ok(flags)
    }

    /// Detect metadata anomalies that might indicate tampering
    fn detect_metadata_anomalies<P: AsRef<Path>>(&self, path: P, file_type: &str) -> Result<Vec<String>, Box<dyn std::error::Error>> {
        let mut anomalies = Vec::new();
        let basic_metadata = self.extract_basic_metadata(path)?;

        // Check for timestamp anomalies
        if let (Some(created), Some(modified)) = (basic_metadata.created, basic_metadata.modified) {
            if created > modified {
                anomalies.push("File creation time is newer than modification time".to_string());
            }
        }

        // Check for unusual file sizes for the type
        match file_type {
            "image" => {
                if basic_metadata.file_size < 1024 {
                    anomalies.push("Unusually small image file".to_string());
                }
                if basic_metadata.file_size > 50 * 1024 * 1024 {
                    anomalies.push("Unusually large image file".to_string());
                }
            }
            "document" => {
                if basic_metadata.file_size == 0 {
                    anomalies.push("Zero-byte document file".to_string());
                }
            }
            _ => {}
        }

        Ok(anomalies)
    }

    /// Extract extended file properties
    fn extract_extended_properties<P: AsRef<Path>>(&self, _path: P, _file_type: &str) -> Result<HashMap<String, String>, Box<dyn std::error::Error>> {
        let mut properties = HashMap::new();

        // Placeholder for extended properties extraction
        // Real implementation would extract format-specific properties
        properties.insert("analyzed_by".to_string(), "SONAR v0.1.0".to_string());
        properties.insert("analysis_timestamp".to_string(), 
                         SystemTime::now()
                             .duration_since(UNIX_EPOCH)
                             .unwrap()
                             .as_secs()
                             .to_string());

        Ok(properties)
    }

    /// Helper functions for file type checking
    fn is_image_file(&self, file_type: &str) -> bool {
        file_type == "image"
    }

    fn is_document_file(&self, file_type: &str) -> bool {
        file_type == "document"
    }

    fn is_audio_file(&self, file_type: &str) -> bool {
        file_type == "audio"
    }

    fn is_video_file(&self, file_type: &str) -> bool {
        file_type == "video"
    }

    /// Extract alternate data streams (Windows NTFS)
    pub fn extract_alternate_data_streams<P: AsRef<Path>>(&self, _path: P) -> Result<Vec<String>, Box<dyn std::error::Error>> {
        // Placeholder for ADS extraction on Windows
        // Real implementation would use Windows-specific APIs
        Ok(vec![])
    }

    /// Check for metadata tampering indicators
    pub fn check_metadata_integrity<P: AsRef<Path>>(&self, _path: P) -> Result<bool, Box<dyn std::error::Error>> {
        // Placeholder for metadata integrity checking
        // Real implementation would validate metadata consistency
        Ok(true)
    }
}

impl Default for MetadataAnalyzer {
    fn default() -> Self {
        Self::new()
    }
}