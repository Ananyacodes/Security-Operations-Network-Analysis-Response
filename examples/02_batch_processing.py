"""
Batch Processing Example

Process multiple files in a directory and generate a consolidated report.
"""

from core_python import SteganographyDetector
from core_python.reporting import ReportGenerator
from pathlib import Path
import sys
import json


def batch_analyze(directory: str):
    """Batch analyze all files in a directory"""
    
    dir_path = Path(directory)
    if not dir_path.exists():
        print(f" Error: Directory not found: {directory}")
        return
    
    # Get all files (excluding directories)
    files = [f for f in dir_path.rglob("*") if f.is_file()]
    
    if not files:
        print(f"️  No files found in {directory}")
        return
    
    print(f" Found {len(files)} files to analyze")
    print("=" * 60)
    
    detector = SteganographyDetector()
    results = []
    
    for idx, file_path in enumerate(files, 1):
        print(f"\n[{idx}/{len(files)}] Analyzing: {file_path.name}")
        
        try:
            result = detector.analyze(str(file_path))
            result['file_name'] = file_path.name
            results.append(result)
            
            # Print summary
            confidence = result['confidence_score']
            status = "️  SUSPICIOUS" if confidence > 0.7 else " CLEAN"
            print(f"    {status} - Confidence: {confidence:.1%}")
            
        except Exception as e:
            print(f"     Error: {e}")
            results.append({
                'file_name': file_path.name,
                'error': str(e),
                'confidence_score': 0.0
            })
    
    # Generate consolidated report
    print("\n" + "=" * 60)
    print(" Generating consolidated report...")
    
    report_gen = ReportGenerator()
    
    # Save detailed JSON report
    output_path = Path("reports") / "batch_analysis.json"
    output_path.parent.mkdir(exist_ok=True)
    
    with open(output_path, 'w') as f:
        json.dump({
            'total_files': len(files),
            'results': results,
            'summary': {
                'suspicious_count': sum(1 for r in results if r.get('confidence_score', 0) > 0.7),
                'clean_count': sum(1 for r in results if r.get('confidence_score', 0) <= 0.7),
                'error_count': sum(1 for r in results if 'error' in r)
            }
        }, f, indent=2)
    
    print(f" Report saved: {output_path}")
    
    # Print summary statistics
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total files analyzed: {len(files)}")
    print(f"Suspicious files: {sum(1 for r in results if r.get('confidence_score', 0) > 0.7)}")
    print(f"Clean files: {sum(1 for r in results if r.get('confidence_score', 0) <= 0.7)}")
    print(f"Errors: {sum(1 for r in results if 'error' in r)}")
    
    # List suspicious files
    suspicious = [r for r in results if r.get('confidence_score', 0) > 0.7]
    if suspicious:
        print("\n️  Suspicious files:")
        for r in suspicious:
            print(f"  - {r['file_name']} ({r['confidence_score']:.1%})")


def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        print("Usage: python 02_batch_processing.py <directory>")
        print("\nExample:")
        print("  python 02_batch_processing.py ./evidence")
        print("  python 02_batch_processing.py /path/to/images")
        sys.exit(1)
    
    directory = sys.argv[1]
    batch_analyze(directory)


if __name__ == "__main__":
    main()
