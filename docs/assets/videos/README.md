# SONAR Demo Videos

This directory contains demonstration videos showing SONAR in action.

## Current Videos:

### ✅ Main Feature Demo (`sonar_demo.mp4`)
**Duration:** ~1 minute  
**Size:** 23 MB  
**Created:** October 20, 2025  
**Content:**
- Steganography detection on sample files
- Deepfake analysis workflow
- HTML report generation and viewing
- Command-line interface demonstration

**Commands demonstrated:**
```bash
python -m core_python.cli --mode stego uploads/20250921_002550_f.txt
python -m core_python.cli --mode deepfake uploads/20250921_002550_f.txt
start reports\sonar_report_XXXXXXXX.html
```

---

## Recommended Demo Videos:

### 1. Quick Start Demo (2-3 minutes)
**Filename:** `quickstart-demo.mp4`
- Installation process
- First analysis run
- Viewing HTML report
- Basic CLI commands

### 2. Network Forensics Demo (3-4 minutes)
**Filename:** `network-analysis-demo.mp4`
- Analyzing PCAP files
- Viewing network flows
- DNS/HTTP inspection
- Threat indicator detection

### 3. Steganography Detection Demo (2-3 minutes)
**Filename:** `stego-detection-demo.mp4`
- Analyzing suspicious images
- LSB detection walkthrough
- Interpreting confidence scores
- Batch processing multiple files

### 4. Python API Tutorial (4-5 minutes)
**Filename:** `python-api-tutorial.mp4`
- Jupyter notebook walkthrough
- API usage examples
- Custom automation scripts
- Integrating with other tools

### 5. Full Workflow Demo (5-7 minutes)
**Filename:** `full-workflow-demo.mp4`
- Real-world investigation scenario
- Multiple analysis modes
- Report generation (JSON, HTML, PDF)
- Evidence documentation

## Recording Best Practices:

### Tools:
- **Windows:** OBS Studio, ShareX, Windows Game Bar (Win+G)
- **Mac:** QuickTime Player, OBS Studio
- **Linux:** OBS Studio, SimpleScreenRecorder, Kazam

### Settings:
- Resolution: 1920x1080 (1080p) or 1280x720 (720p)
- Frame rate: 30 FPS (60 FPS for smooth cursor movement)
- Format: MP4 (H.264 codec, AAC audio)
- Bitrate: 2-5 Mbps for good quality/size balance

### Recording Tips:
1. **Clean Environment:** Close unnecessary windows/tabs
2. **Terminal Setup:** Use large, readable fonts (14-16pt)
3. **Cursor:** Enable cursor highlighting (yellow circle on Windows)
4. **Pace:** Speak slowly, pause between commands
5. **Captions:** Add text overlays for key points
6. **Length:** Keep under 5 minutes (attention span)
7. **Audio:** Use decent microphone, reduce background noise

### Video Structure:
```
0:00 - Introduction (what you'll demonstrate)
0:15 - Setup/prerequisites
0:30 - Main demonstration
X:XX - Results/output review
X:XX - Quick recap and next steps
```

## File Size Management:

Videos can be large. Consider these options:

### Option 1: Git LFS (Large File Storage)
```bash
# Install Git LFS
git lfs install

# Track video files
git lfs track "*.mp4"
git lfs track "*.mov"
git add .gitattributes
git commit -m "Configure Git LFS for videos"
```

### Option 2: External Hosting
Upload to YouTube/Vimeo and link in README:
- YouTube: Unlisted videos for direct linking
- Vimeo: Professional presentation
- GitHub Releases: Attach to release tags

### Option 3: GIF Animations (for short demos)
Convert short clips to GIF (under 10MB):
```bash
# Using ffmpeg
ffmpeg -i demo.mp4 -vf "fps=15,scale=800:-1" -t 10 demo.gif

# Using gifski (best quality)
gifski -o demo.gif --fps 15 --width 800 frame*.png
```

## Compression:

Compress videos before committing:
```bash
# Using ffmpeg (good quality, smaller size)
ffmpeg -i input.mp4 -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 128k output.mp4

# High compression (for very long videos)
ffmpeg -i input.mp4 -c:v libx264 -crf 28 -preset slow output.mp4
```

## Adding Videos to README:

### Embedded (GitHub now supports video):
```markdown
https://github.com/user-attachments/assets/video-id.mp4
```

### Thumbnail with Link:
```markdown
[![Demo Video](https://img.youtube.com/vi/VIDEO_ID/maxresdefault.jpg)](https://www.youtube.com/watch?v=VIDEO_ID)
```

### GIF Animation:
```markdown
![SONAR Demo](docs/assets/videos/demo.gif)
```
