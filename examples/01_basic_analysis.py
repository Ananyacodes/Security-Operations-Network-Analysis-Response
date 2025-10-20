"""
Basic SONAR Analysis Example

This example demonstrates basic usage of SONAR for analyzing a single file.
"""

from core_python import SteganographyDetector, DeepfakeDetector
from core_python.reporting import ReportGenerator
from pathlib import Path
import sys


def analyze_file(file_path: str):
    """Analyze a file for steganography and deepfakes"""
    
    print(f" Analyzing: {file_path}")
    print("=" * 60)
    
    # Initialize detectors
    stego_detector = SteganographyDetector()
    deepfake_detector = DeepfakeDetector()
    
    # Run analyses
    print("\n Running steganography detection...")
    try:
        stego_result = stego_detector.analyze(file_path)
        print(f"   Confidence: {stego_result['confidence_score']:.1%}")
        print(f"   Entropy: {stego_result.get('entropy', 'N/A')}")
        
        if stego_result['suspicious_indicators']:
            print(f"   ️  Suspicious indicators:")
            for indicator in stego_result['suspicious_indicators']:
                print(f"      - {indicator}")
    except Exception as e:
        print(f"    Error: {e}")
        stego_result = {"error": str(e)}
    
    print("\n Running deepfake detection...")
    try:
        deepfake_result = deepfake_detector.analyze(file_path)
        print(f"   Deepfake probability: {deepfake_result['deepfake_probability']:.1%}")
        print(f"   Confidence: {deepfake_result['confidence_score']:.1%}")
    except Exception as e:
        print(f"    Error: {e}")
        deepfake_result = {"error": str(e)}
    
    # Generate report
    print("\n Generating report...")
    report_gen = ReportGenerator()
    
    combined_results = {
        "steganography": stego_result,
        "deepfake": deepfake_result
    }
    
    # Generate HTML report
    html_report = report_gen.generate(
        combined_results,
        output_dir="./reports",
        format="html"
    )
    print(f"    HTML Report: {html_report}")
    
    # Generate JSON report
    json_report = report_gen.generate(
        combined_results,
        output_dir="./reports",
        format="json"
    )
    print(f"    JSON Report: {json_report}")
    
    print("\n Analysis complete!")
    
    # Print summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    if 'error' not in stego_result:
        status = "️  SUSPICIOUS" if stego_result['confidence_score'] > 0.7 else " CLEAN"
        print(f"Steganography: {status} ({stego_result['confidence_score']:.1%})")
    
    if 'error' not in deepfake_result:
        status = "️  SUSPICIOUS" if deepfake_result['deepfake_probability'] > 0.7 else " CLEAN"
        print(f"Deepfake: {status} ({deepfake_result['deepfake_probability']:.1%})")


def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        print("Usage: python 01_basic_analysis.py <file_path>")
        print("\nExample:")
        print("  python 01_basic_analysis.py image.png")
        print("  python 01_basic_analysis.py video.mp4")
        sys.exit(1)
    
    file_path = sys.argv[1]
    
    if not Path(file_path).exists():
        print(f" Error: File not found: {file_path}")
        sys.exit(1)
    
    analyze_file(file_path)


if __name__ == "__main__":
    main()
