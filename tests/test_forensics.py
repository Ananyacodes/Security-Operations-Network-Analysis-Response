"""
Test Suite for SONAR Forensics Module

Comprehensive tests for the digital forensics analysis capabilities
including file system analysis, artifact extraction, and timeline generation.
"""

import unittest
import tempfile
import os
from pathlib import Path
import sys

# Add the parent directory to Python path to import SONAR modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from core_python.forensics import ForensicsAnalyzer
from bindings import rust_engine, analyze_file_forensics


class TestForensicsAnalyzer(unittest.TestCase):
    """Test cases for the ForensicsAnalyzer class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.analyzer = ForensicsAnalyzer()
        self.temp_dir = tempfile.mkdtemp()
        self.test_files = []
        
        # Create test files
        self.create_test_files()
    
    def tearDown(self):
        """Clean up test fixtures"""
        # Clean up test files
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def create_test_files(self):
        """Create various test files for analysis"""
        # Text file
        text_file = Path(self.temp_dir) / "test.txt"
        text_file.write_text("This is a test file for forensics analysis.")
        self.test_files.append(text_file)
        
        # Binary file with specific header
        binary_file = Path(self.temp_dir) / "test.bin"
        binary_file.write_bytes(b"\x89PNG\r\n\x1a\n" + b"fake png data" * 100)
        self.test_files.append(binary_file)
        
        # Empty file
        empty_file = Path(self.temp_dir) / "empty.dat"
        empty_file.touch()
        self.test_files.append(empty_file)
    
    def test_analyzer_initialization(self):
        """Test that the analyzer initializes correctly"""
        self.assertIsInstance(self.analyzer, ForensicsAnalyzer)
        self.assertIn('filesystem', self.analyzer.enabled_modules)
    
    def test_file_analysis(self):
        """Test analysis of individual files"""
        for test_file in self.test_files:
            with self.subTest(file=test_file.name):
                result = self.analyzer.analyze_path(test_file)
                
                self.assertIsInstance(result, dict)
                self.assertIn('evidence_type', result)
                self.assertIn('artifacts', result)
                self.assertIn('timeline', result)
                self.assertIn('metadata', result)
                
                # Check that file metadata is captured
                self.assertIn('file_size', result['metadata'])
                self.assertEqual(result['evidence_type'], 'FileSystem')
    
    def test_directory_analysis(self):
        """Test analysis of directories"""
        result = self.analyzer.analyze_path(self.temp_dir)
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['evidence_type'], 'FileSystem')
        self.assertIn('directory_analysis', result)
        self.assertTrue(result['directory_analysis'])
        self.assertIn('total_files', result['metadata'])
        self.assertGreater(int(result['metadata']['total_files']), 0)
    
    def test_file_hash_calculation(self):
        """Test file hash calculation"""
        test_file = self.test_files[0]  # Use the text file
        hash_value = self.analyzer._calculate_file_hash(test_file)
        
        self.assertIsInstance(hash_value, str)
        self.assertEqual(len(hash_value), 64)  # SHA-256 hash length
        self.assertTrue(all(c in '0123456789abcdef' for c in hash_value))
    
    def test_file_signature_analysis(self):
        """Test file signature detection"""
        # Test PNG signature detection
        png_file = self.test_files[1]  # Binary file with PNG header
        signature = self.analyzer._analyze_file_signature(png_file)
        
        self.assertEqual(signature, "PNG")
    
    def test_nonexistent_file(self):
        """Test handling of non-existent files"""
        with self.assertRaises(Exception):
            self.analyzer.analyze_path("/nonexistent/file.txt")
    
    def test_deleted_file_extraction(self):
        """Test deleted file extraction capability"""
        # This is a placeholder test - real implementation would test actual deletion recovery
        result = self.analyzer.extract_deleted_files(self.temp_dir)
        self.assertIsInstance(result, list)
    
    def test_network_capture_analysis(self):
        """Test network capture analysis capability"""
        # Create a mock PCAP file
        mock_pcap = Path(self.temp_dir) / "test.pcap"
        mock_pcap.write_bytes(b"\xd4\xc3\xb2\xa1" + b"mock pcap data" * 50)
        
        result = self.analyzer.analyze_network_capture(mock_pcap)
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['evidence_type'], 'Network')
    
    def test_memory_dump_analysis(self):
        """Test memory dump analysis capability"""
        # Create a mock memory dump
        mock_dump = Path(self.temp_dir) / "memory.dmp"
        mock_dump.write_bytes(b"PAGEDUMP" + b"mock memory data" * 100)
        
        result = self.analyzer.analyze_memory_dump(mock_dump)
        
        self.assertIsInstance(result, dict)
        self.assertEqual(result['evidence_type'], 'Memory')


class TestRustEngineIntegration(unittest.TestCase):
    """Test cases for Rust engine integration"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.temp_dir = tempfile.mkdtemp()
        
        # Create a test file
        self.test_file = Path(self.temp_dir) / "test_file.txt"
        self.test_file.write_text("Test content for Rust engine integration")
    
    def tearDown(self):
        """Clean up test fixtures"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_rust_engine_availability(self):
        """Test if Rust engine is available"""
        from bindings import is_rust_engine_available, get_engine_info
        
        # Should not fail regardless of whether Rust engine is available
        available = is_rust_engine_available()
        self.assertIsInstance(available, bool)
        
        info = get_engine_info()
        self.assertIsInstance(info, dict)
        self.assertIn('rust_available', info)
        self.assertIn('fallback_mode', info)
        self.assertIn('version', info)
    
    def test_rust_forensics_analysis(self):
        """Test Rust forensics analysis"""
        result = analyze_file_forensics(str(self.test_file))
        
        self.assertIsInstance(result, dict)
        self.assertIn('file_path', result)
        self.assertIn('evidence_type', result)
        
        # Should work in both Rust and fallback modes
        self.assertTrue(result['file_path'] == str(self.test_file) or 
                       result.get('engine') == 'python_fallback')


class TestForensicsPerformance(unittest.TestCase):
    """Performance tests for forensics analysis"""
    
    def setUp(self):
        """Set up performance test fixtures"""
        self.analyzer = ForensicsAnalyzer()
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """Clean up performance test fixtures"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_large_file_analysis_performance(self):
        """Test performance with large files"""
        import time
        
        # Create a large test file (1MB)
        large_file = Path(self.temp_dir) / "large_file.dat"
        large_file.write_bytes(b"A" * (1024 * 1024))
        
        start_time = time.time()
        result = self.analyzer.analyze_path(large_file)
        end_time = time.time()
        
        analysis_time = end_time - start_time
        
        # Analysis should complete within reasonable time (adjust threshold as needed)
        self.assertLess(analysis_time, 10.0, "Large file analysis took too long")
        self.assertIsInstance(result, dict)
    
    def test_many_files_analysis_performance(self):
        """Test performance with many small files"""
        import time
        
        # Create many small files
        num_files = 100
        for i in range(num_files):
            small_file = Path(self.temp_dir) / f"small_file_{i}.txt"
            small_file.write_text(f"Small file content {i}")
        
        start_time = time.time()
        result = self.analyzer.analyze_path(self.temp_dir)
        end_time = time.time()
        
        analysis_time = end_time - start_time
        
        # Should complete within reasonable time
        self.assertLess(analysis_time, 30.0, "Many files analysis took too long")
        self.assertIsInstance(result, dict)
        self.assertTrue(result.get('directory_analysis', False))


def run_forensics_tests():
    """Run all forensics tests"""
    # Create test suite
    test_suite = unittest.TestSuite()
    
    # Add test cases
    test_suite.addTest(unittest.makeSuite(TestForensicsAnalyzer))
    test_suite.addTest(unittest.makeSuite(TestRustEngineIntegration))
    test_suite.addTest(unittest.makeSuite(TestForensicsPerformance))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    return result


if __name__ == '__main__':
    print("Running SONAR Forensics Tests...")
    print("=" * 50)
    
    result = run_forensics_tests()
    
    if result.wasSuccessful():
        print("\n✅ All forensics tests passed!")
    else:
        print(f"\n❌ {len(result.failures)} test(s) failed, {len(result.errors)} error(s)")
        
        if result.failures:
            print("\nFailures:")
            for test, traceback in result.failures:
                print(f"- {test}: {traceback}")
        
        if result.errors:
            print("\nErrors:")
            for test, traceback in result.errors:
                print(f"- {test}: {traceback}")
    
    print(f"\nTests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")