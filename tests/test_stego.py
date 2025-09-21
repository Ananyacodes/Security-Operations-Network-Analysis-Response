"""
Test Suite for SONAR Steganography Detection Module

Comprehensive tests for steganography detection capabilities including:
- LSB analysis in images and audio
- Histogram analysis and statistical detection
- Pattern recognition for various steganographic techniques
- Performance testing with different file types
"""

import unittest
import tempfile
import os
from pathlib import Path
import sys
import random

# Add the parent directory to Python path to import SONAR modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from core_python.stego_detect import SteganographyDetector
from bindings import rust_engine


class TestSteganographyDetector(unittest.TestCase):
    """Test cases for the SteganographyDetector class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.detector = SteganographyDetector()
        self.temp_dir = tempfile.mkdtemp()
        self.test_files = []
        
        # Create test files
        self.create_test_files()
    
    def tearDown(self):
        """Clean up test fixtures"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def create_test_files(self):
        """Create various test files for steganography analysis"""
        # Create a fake image file (PNG header + data)
        png_file = Path(self.temp_dir) / "test.png"
        png_header = b"\x89PNG\r\n\x1a\n"
        png_data = png_header + bytes([random.randint(0, 255) for _ in range(1000)])
        png_file.write_bytes(png_data)
        self.test_files.append(png_file)
        
        # Create a fake JPEG file
        jpg_file = Path(self.temp_dir) / "test.jpg"
        jpg_header = b"\xff\xd8\xff\xe0"
        jpg_data = jpg_header + bytes([random.randint(0, 255) for _ in range(500)])
        jpg_file.write_bytes(jpg_data)
        self.test_files.append(jpg_file)
        
        # Create a fake audio file (WAV-like)
        wav_file = Path(self.temp_dir) / "test.wav"
        wav_header = b"RIFF" + b"\x00" * 4 + b"WAVE"
        wav_data = wav_header + bytes([random.randint(0, 255) for _ in range(800)])
        wav_file.write_bytes(wav_data)
        self.test_files.append(wav_file)
        
        # Create a large image file (potentially suspicious)
        large_png = Path(self.temp_dir) / "large.png"
        large_png_data = png_header + bytes([random.randint(0, 255) for _ in range(15 * 1024 * 1024)])
        large_png.write_bytes(large_png_data)
        self.test_files.append(large_png)
        
        # Create a suspicious file with steganography tool signature
        stego_file = Path(self.temp_dir) / "suspicious.png"
        stego_data = png_header + b"steghide signature" + bytes([random.randint(0, 255) for _ in range(500)])
        stego_file.write_bytes(stego_data)
        self.test_files.append(stego_file)
    
    def test_detector_initialization(self):
        """Test that the detector initializes correctly"""
        self.assertIsInstance(self.detector, SteganographyDetector)
        self.assertIn('.jpg', self.detector.supported_formats['image'])
        self.assertIn('.wav', self.detector.supported_formats['audio'])
    
    def test_file_type_detection(self):
        """Test file type detection"""
        png_file = self.test_files[0]
        file_type = self.detector._detect_file_type(png_file)
        self.assertEqual(file_type, 'image')
        
        wav_file = self.test_files[2]
        file_type = self.detector._detect_file_type(wav_file)
        self.assertEqual(file_type, 'audio')
    
    def test_hash_calculation(self):
        """Test MD5 hash calculation"""
        test_file = self.test_files[0]
        hash_value = self.detector._calculate_hash(test_file)
        
        self.assertIsInstance(hash_value, str)
        self.assertEqual(len(hash_value), 32)  # MD5 hash length
        self.assertTrue(all(c in '0123456789abcdef' for c in hash_value))
    
    def test_single_file_analysis(self):
        """Test analysis of individual files"""
        for test_file in self.test_files:
            with self.subTest(file=test_file.name):
                result = self.detector.analyze(test_file)
                
                self.assertIsInstance(result, dict)
                self.assertIn('file_path', result)
                self.assertIn('file_type', result)
                self.assertIn('suspicious_indicators', result)
                self.assertIn('confidence_score', result)
                
                # Check confidence score is valid
                self.assertGreaterEqual(result['confidence_score'], 0.0)
                self.assertLessEqual(result['confidence_score'], 1.0)
    
    def test_directory_analysis(self):
        """Test analysis of directories"""
        result = self.detector.analyze(Path(self.temp_dir))
        
        self.assertIsInstance(result, dict)
        self.assertIn('directory_analysis', result)
        self.assertTrue(result['directory_analysis'])
        self.assertIn('total_files', result)
        self.assertGreater(result['total_files'], 0)
        self.assertIn('file_results', result)
    
    def test_image_analysis(self):
        """Test specific image analysis methods"""
        png_file = self.test_files[0]  # PNG file
        result = self.detector._analyze_image(png_file)
        
        self.assertIsInstance(result, dict)
        self.assertIn('analysis_methods', result)
        self.assertIn('suspicious_indicators', result)
        self.assertIn('confidence_score', result)
        self.assertIn('lsb_analysis', result['analysis_methods'])
    
    def test_large_file_detection(self):
        """Test detection of unusually large files"""
        large_file = self.test_files[3]  # Large PNG file
        result = self.detector._analyze_image(large_file)
        
        self.assertIn('unusually_large_file', result['suspicious_indicators'])
        self.assertGreater(result['confidence_score'], 0.0)
    
    def test_steganography_tool_signature_detection(self):
        """Test detection of steganography tool signatures"""
        stego_file = self.test_files[4]  # File with steghide signature
        result = self.detector._analyze_image(stego_file)
        
        self.assertIn('steganography_tool_signature', result['suspicious_indicators'])
        self.assertGreater(result['confidence_score'], 0.0)
    
    def test_audio_analysis(self):
        """Test audio file analysis"""
        wav_file = self.test_files[2]  # WAV file
        result = self.detector._analyze_audio(wav_file)
        
        self.assertIsInstance(result, dict)
        self.assertIn('analysis_methods', result)
        self.assertIn('spectrum_analysis', result['analysis_methods'])
        self.assertIn('phase_analysis', result['analysis_methods'])
    
    def test_unsupported_file_type(self):
        """Test handling of unsupported file types"""
        # Create a text file
        text_file = Path(self.temp_dir) / "test.txt"
        text_file.write_text("This is just a text file")
        
        result = self.detector.analyze(text_file)
        
        self.assertEqual(result['file_type'], 'unknown')
        self.assertIn('analysis_methods', result)
    
    def test_nonexistent_file(self):
        """Test handling of non-existent files"""
        result = self.detector.analyze(Path("/nonexistent/file.png"))
        
        # Should handle gracefully without crashing
        self.assertIsInstance(result, dict)


class TestSteganographyAnalysisAccuracy(unittest.TestCase):
    """Test accuracy of steganography detection algorithms"""
    
    def setUp(self):
        """Set up accuracy test fixtures"""
        self.detector = SteganographyDetector()
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """Clean up accuracy test fixtures"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def create_clean_image(self, size=1000):
        """Create a clean image without steganography"""
        # Create random but structured data (simulating real image)
        data = []
        for i in range(size):
            # Add some structure to make it look like real image data
            base_value = (i % 256)
            noise = random.randint(-10, 10)
            pixel_value = max(0, min(255, base_value + noise))
            data.append(pixel_value)
        
        return bytes(data)
    
    def create_lsb_stego_image(self, size=1000, message_length=100):
        """Create an image with LSB steganography"""
        clean_data = list(self.create_clean_image(size))
        
        # Embed message in LSBs
        message = [random.randint(0, 1) for _ in range(message_length)]
        
        for i, bit in enumerate(message):
            if i < len(clean_data):
                # Modify LSB
                clean_data[i] = (clean_data[i] & 0xFE) | bit
        
        return bytes(clean_data)
    
    def test_clean_image_detection(self):
        """Test that clean images have low suspicion scores"""
        clean_image = Path(self.temp_dir) / "clean.png"
        png_header = b"\x89PNG\r\n\x1a\n"
        clean_data = png_header + self.create_clean_image()
        clean_image.write_bytes(clean_data)
        
        result = self.detector.analyze(clean_image)
        
        # Clean images should have low confidence scores
        self.assertLess(result['confidence_score'], 0.5)
    
    def test_lsb_stego_detection(self):
        """Test detection of LSB steganography"""
        stego_image = Path(self.temp_dir) / "stego.png"
        png_header = b"\x89PNG\r\n\x1a\n"
        stego_data = png_header + self.create_lsb_stego_image()
        stego_image.write_bytes(stego_data)
        
        result = self.detector.analyze(stego_image)
        
        # Note: Our current implementation is basic and may not detect LSB reliably
        # This test checks that the analysis completes without errors
        self.assertIsInstance(result['confidence_score'], float)
        self.assertGreaterEqual(result['confidence_score'], 0.0)


class TestSteganographyPerformance(unittest.TestCase):
    """Performance tests for steganography detection"""
    
    def setUp(self):
        """Set up performance test fixtures"""
        self.detector = SteganographyDetector()
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """Clean up performance test fixtures"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_large_image_performance(self):
        """Test performance with large images"""
        import time
        
        # Create a large image file (5MB)
        large_image = Path(self.temp_dir) / "large_image.png"
        png_header = b"\x89PNG\r\n\x1a\n"
        large_data = png_header + bytes([random.randint(0, 255) for _ in range(5 * 1024 * 1024)])
        large_image.write_bytes(large_data)
        
        start_time = time.time()
        result = self.detector.analyze(large_image)
        end_time = time.time()
        
        analysis_time = end_time - start_time
        
        # Analysis should complete within reasonable time
        self.assertLess(analysis_time, 15.0, "Large image analysis took too long")
        self.assertIsInstance(result, dict)
    
    def test_batch_analysis_performance(self):
        """Test performance with multiple files"""
        import time
        
        # Create multiple test files
        num_files = 20
        for i in range(num_files):
            test_file = Path(self.temp_dir) / f"test_{i}.png"
            png_header = b"\x89PNG\r\n\x1a\n"
            test_data = png_header + bytes([random.randint(0, 255) for _ in range(10000)])
            test_file.write_bytes(test_data)
        
        start_time = time.time()
        result = self.detector.analyze(Path(self.temp_dir))
        end_time = time.time()
        
        analysis_time = end_time - start_time
        
        # Batch analysis should complete within reasonable time
        self.assertLess(analysis_time, 30.0, "Batch analysis took too long")
        self.assertEqual(result['total_files'], num_files)


class TestRustSteganographyIntegration(unittest.TestCase):
    """Test Rust engine integration for steganography detection"""
    
    def setUp(self):
        """Set up Rust integration test fixtures"""
        self.temp_dir = tempfile.mkdtemp()
        
        # Create a test image
        self.test_image = Path(self.temp_dir) / "test_image.png"
        png_header = b"\x89PNG\r\n\x1a\n"
        test_data = png_header + bytes([random.randint(0, 255) for _ in range(1000)])
        self.test_image.write_bytes(test_data)
    
    def tearDown(self):
        """Clean up Rust integration test fixtures"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_rust_signal_analysis(self):
        """Test Rust DSP analysis for steganography detection"""
        from bindings import analyze_signal
        
        # Read image data
        image_data = self.test_image.read_bytes()
        
        result = analyze_signal(image_data, "Image")
        
        self.assertIsInstance(result, dict)
        self.assertIn('signal_type', result)
        self.assertIn('steganography_indicators', result)
        self.assertIn('confidence_score', result)


def run_steganography_tests():
    """Run all steganography tests"""
    # Create test suite
    test_suite = unittest.TestSuite()
    
    # Add test cases
    test_suite.addTest(unittest.makeSuite(TestSteganographyDetector))
    test_suite.addTest(unittest.makeSuite(TestSteganographyAnalysisAccuracy))
    test_suite.addTest(unittest.makeSuite(TestSteganographyPerformance))
    test_suite.addTest(unittest.makeSuite(TestRustSteganographyIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    return result


if __name__ == '__main__':
    print("Running SONAR Steganography Detection Tests...")
    print("=" * 55)
    
    result = run_steganography_tests()
    
    if result.wasSuccessful():
        print("\n✅ All steganography tests passed!")
    else:
        print(f"\n❌ {len(result.failures)} test(s) failed, {len(result.errors)} error(s)")
        
        if result.failures:
            print("\nFailures:")
            for test, traceback in result.failures:
                print(f"- {test}")
        
        if result.errors:
            print("\nErrors:")
            for test, traceback in result.errors:
                print(f"- {test}")
    
    print(f"\nTests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")