"""
SONAR Command Line Interface
Main entry point for the digital forensics toolkit
"""

import argparse
import sys
from pathlib import Path

from .stego_detect import SteganographyDetector
from .deepfake_check import DeepfakeDetector
from .reporting import ReportGenerator


def create_parser():
    """Create and configure argument parser"""
    parser = argparse.ArgumentParser(
        description="SONAR - Digital Forensics and Steganography Detection Toolkit"
    )
    
    parser.add_argument(
        "input_path",
        type=Path,
        help="Path to file or directory to analyze"
    )
    
    parser.add_argument(
        "-o", "--output",
        type=Path,
        help="Output directory for reports (default: ./reports)"
    )
    
    parser.add_argument(
        "--mode",
        choices=["stego", "deepfake", "full"],
        default="full",
        help="Analysis mode (default: full)"
    )
    
    parser.add_argument(
        "--format",
        choices=["json", "html", "pdf"],
        default="html",
        help="Report format (default: html)"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose output"
    )
    
    return parser


def main():
    """Main CLI entry point"""
    parser = create_parser()
    args = parser.parse_args()
    
    if not args.input_path.exists():
        print(f"Error: Input path '{args.input_path}' does not exist")
        sys.exit(1)
    
    # Initialize components
    stego_detector = SteganographyDetector()
    deepfake_detector = DeepfakeDetector()
    report_generator = ReportGenerator()
    
    results = {}
    
    try:
        if args.mode in ["stego", "full"]:
            if args.verbose:
                print("Running steganography detection...")
            results["steganography"] = stego_detector.analyze(args.input_path)
        
        if args.mode in ["deepfake", "full"]:
            if args.verbose:
                print("Running deepfake detection...")
            results["deepfake"] = deepfake_detector.analyze(args.input_path)
        
        # Generate report
        output_dir = args.output or Path("./reports")
        report_path = report_generator.generate(
            results, 
            output_dir, 
            format=args.format
        )
        
        print(f"Analysis complete. Report saved to: {report_path}")
        
    except Exception as e:
        print(f"Error during analysis: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()