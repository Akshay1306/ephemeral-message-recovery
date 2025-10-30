"""
Comprehensive test suite
Tests all major components
"""

import os
import sys

sys.path.insert(0, 'src')

def test_all():
    """Run all tests"""
    print("=" * 70)
    print("COMPREHENSIVE TEST SUITE")
    print("=" * 70)
    print()
    
    tests = [
        ("SQLite Parser", "src/sqlite_parser.py"),
        ("WAL Parser", "src/wal_parser.py"),
        ("Cache Scanner", "src/cache_scanner.py"),
        ("Signal Analyzer", "src/signal_analyzer.py"),
        ("Crypto Utils", "src/crypto_utils.py"),
        ("Correlation Engine", "src/correlation_engine.py"),
        ("Report Generator", "src/report_generator.py"),
        ("Utils", "src/utils.py"),
    ]
    
    passed = 0
    failed = 0
    
    for test_name, test_file in tests:
        print(f"\nTesting: {test_name}")
        print("-" * 70)
        
        try:
            # Run the test
            result = os.system(f"python {test_file}")
            
            if result == 0:
                print(f"✅ {test_name} - PASSED")
                passed += 1
            else:
                print(f"❌ {test_name} - FAILED")
                failed += 1
        except Exception as e:
            print(f"❌ {test_name} - ERROR: {e}")
            failed += 1
    
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Total: {len(tests)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print("=" * 70)
    
    return failed == 0


if __name__ == "__main__":
    success = test_all()
    sys.exit(0 if success else 1)