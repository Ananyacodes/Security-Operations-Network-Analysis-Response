# Contributing Screenshots and Videos

Thank you for helping document SONAR! Visual content greatly helps new users understand the tool.

## What We Need

### High Priority:
- [ ] CLI basic analysis screenshot
- [ ] HTML report overview
- [ ] Network forensics PCAP analysis
- [ ] Quick start demo video (2-3 min)

### Nice to Have:
- [ ] Steganography detection results
- [ ] Deepfake analysis output
- [ ] Batch processing workflow
- [ ] Python API examples in Jupyter
- [ ] Docker deployment demo
- [ ] Full investigation workflow video

## Quick Guide

### Screenshots:
1. Run analysis: `sonar analyze sample.jpg --mode full --format html`
2. Capture screen: Windows (Win+Shift+S), Mac (Cmd+Shift+4)
3. Save to: `docs/assets/images/descriptive-name.png`
4. Update main README with image reference

### Demo Videos:
1. Record with OBS Studio or Windows Game Bar
2. Keep under 3 minutes
3. Use 1080p, 30fps, MP4 format
4. Save to: `docs/assets/videos/demo-name.mp4`
5. Consider YouTube upload for large files

## Submission Process

1. Fork the repository
2. Add your media files to `docs/assets/`
3. Update README.md with references
4. Open a Pull Request with:
   - Brief description of what's shown
   - Any special setup needed
   - License confirmation (media under same MIT license)

## Quality Guidelines

### Screenshots:
- Resolution: 1920x1080 or 1280x720
- Format: PNG (UI), JPEG (photos)
- Size: Under 2MB each
- Clear, readable text
- No sensitive data visible

### Videos:
- Resolution: 1920x1080 preferred
- Format: MP4 (H.264)
- Length: 2-5 minutes
- Include audio narration if possible
- Add captions/text overlays
- Compress before committing

## Tools & Resources

**Screen Recording:**
- OBS Studio (free, all platforms)
- ShareX (Windows)
- QuickTime Player (Mac)

**Video Editing:**
- DaVinci Resolve (free)
- Shotcut (free, open source)
- FFmpeg (command-line)

**Compression:**
```bash
# Compress video
ffmpeg -i input.mp4 -c:v libx264 -crf 23 output.mp4

# Optimize image
python -m pip install pillow
python -c "from PIL import Image; img=Image.open('in.png'); img.thumbnail((1920,1080)); img.save('out.png', optimize=True)"
```

## Questions?

Open an issue or discussion on GitHub!
