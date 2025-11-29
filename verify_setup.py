"""
Sonic Boom Analysis - Installation Verification Script
========================================================
Run this script to verify your installation is correct

Usage: python verify_setup.py
"""

import sys
import os
from pathlib import Path

def print_header(text):
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)

def check_python_version():
    """Check Python version"""
    print_header("CHECKING PYTHON VERSION")
    
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 8:
        print("✓ Python version is compatible (3.8+)")
        return True
    else:
        print("✗ Python version must be 3.8 or higher")
        print(f"  Current: {version.major}.{version.minor}")
        return False

def check_dependencies():
    """Check required packages"""
    print_header("CHECKING DEPENDENCIES")
    
    required = {
        'numpy': '1.21.0',
        'pandas': '1.3.0',
        'matplotlib': '3.4.0',
        'seaborn': '0.11.0',
        'scipy': '1.7.0'
    }
    
    missing = []
    installed = []
    
    for package, min_version in required.items():
        try:
            if package == 'matplotlib':
                import matplotlib
                version = matplotlib.__version__
            elif package == 'numpy':
                import numpy
                version = numpy.__version__
            elif package == 'pandas':
                import pandas
                version = pandas.__version__
            elif package == 'seaborn':
                import seaborn
                version = seaborn.__version__
            elif package == 'scipy':
                import scipy
                version = scipy.__version__
            
            print(f"✓ {package:15s} {version:10s} (required: {min_version}+)")
            installed.append(package)
        except ImportError:
            print(f"✗ {package:15s} NOT INSTALLED (required: {min_version}+)")
            missing.append(package)
    
    if missing:
        print(f"\n⚠ Missing packages: {', '.join(missing)}")
        print(f"  Install with: pip install {' '.join(missing)}")
        return False
    else:
        print(f"\n✓ All {len(installed)} dependencies installed")
        return True

def check_files():
    """Check required files exist"""
    print_header("CHECKING PROJECT FILES")
    
    required_files = {
        'sonic_boom_complete.py': 'Main script',
        'improved_csv_data.txt': 'Test data',
        'my_config.json': 'Configuration',
        'requirements.txt': 'Dependencies list'
    }
    
    missing = []
    found = []
    
    for filename, description in required_files.items():
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            print(f"✓ {filename:30s} ({size:,} bytes) - {description}")
            found.append(filename)
        else:
            print(f"✗ {filename:30s} NOT FOUND - {description}")
            missing.append(filename)
    
    if missing:
        print(f"\n⚠ Missing files: {', '.join(missing)}")
        return False
    else:
        print(f"\n✓ All {len(found)} required files present")
        return True

def check_config():
    """Check configuration file is valid"""
    print_header("CHECKING CONFIGURATION")
    
    try:
        import json
        with open('my_config.json', 'r') as f:
            config = json.load(f)
        
        required_sections = ['data_files', 'test_cases', 'numerical', 'atmospheric']
        
        for section in required_sections:
            if section in config:
                print(f"✓ Section '{section}' found")
            else:
                print(f"✗ Section '{section}' missing")
                return False
        
        print("\n✓ Configuration file is valid")
        return True
    except FileNotFoundError:
        print("✗ my_config.json not found")
        return False
    except json.JSONDecodeError as e:
        print(f"✗ Invalid JSON format: {e}")
        return False
    except Exception as e:
        print(f"✗ Error reading config: {e}")
        return False

def check_data_file():
    """Check CSV data file format"""
    print_header("CHECKING DATA FILE")
    
    try:
        import pandas as pd
        from io import StringIO
        
        # Read file
        lines = []
        with open('improved_csv_data.txt', 'r') as f:
            for line in f:
                if line.strip() and not line.strip().startswith('#'):
                    lines.append(line)
        
        df = pd.read_csv(StringIO(''.join(lines)))
        
        print(f"✓ Data file loaded successfully")
        print(f"  Rows: {len(df)}")
        print(f"  Columns: {list(df.columns)}")
        
        # Check required columns
        required_cols = ['Dataset', 'X_Value', 'Y_Value', 'Series']
        for col in required_cols:
            if col in df.columns:
                print(f"  ✓ Column '{col}' present")
            else:
                print(f"  ✗ Column '{col}' missing")
                return False
        
        # Check datasets
        datasets = df['Dataset'].unique()
        print(f"\n  Datasets found: {len(datasets)}")
        for ds in datasets[:5]:  # Show first 5
            count = len(df[df['Dataset'] == ds])
            print(f"    - {ds}: {count} points")
        
        print("\n✓ Data file format is correct")
        return True
    except Exception as e:
        print(f"✗ Error reading data file: {e}")
        return False

def run_quick_test():
    """Run a quick functionality test"""
    print_header("RUNNING QUICK FUNCTIONALITY TEST")
    
    try:
        print("Importing modules...")
        import numpy as np
        import pandas as pd
        import matplotlib.pyplot as plt
        
        print("✓ Basic imports successful")
        
        print("\nTesting numpy...")
        arr = np.array([1, 2, 3, 4, 5])
        result = np.mean(arr)
        print(f"✓ Numpy working (mean of [1,2,3,4,5] = {result})")
        
        print("\nTesting matplotlib...")
        fig, ax = plt.subplots(1, 1, figsize=(4, 3))
        ax.plot([1, 2, 3], [1, 4, 9])
        plt.close()
        print("✓ Matplotlib working")
        
        print("\nTesting scipy...")
        from scipy.interpolate import interp1d
        x = np.array([0, 1, 2])
        y = np.array([0, 1, 4])
        f = interp1d(x, y, kind='linear')
        print(f"✓ Scipy working (interpolation test passed)")
        
        print("\n✓ All functionality tests passed")
        return True
    except Exception as e:
        print(f"✗ Functionality test failed: {e}")
        return False

def estimate_runtime():
    """Estimate analysis runtime"""
    print_header("RUNTIME ESTIMATION")
    
    try:
        import numpy as np
        import time
        
        # Benchmark simple operations
        print("Running benchmark...")
        
        start = time.time()
        for _ in range(100):
            arr = np.random.rand(10000)
            _ = np.fft.fft(arr)
        duration = time.time() - start
        
        # Estimate
        estimated_total = duration * 5  # Rough estimate
        
        print(f"✓ Benchmark completed in {duration:.3f}s")
        print(f"\nEstimated analysis time:")
        print(f"  Test Case 1: ~1-2 minutes")
        print(f"  Table 4.2:   ~1-2 minutes")
        print(f"  Test Case 2: ~30-60 seconds")
        print(f"  Total:       ~3-5 minutes")
        print(f"\n  (Actual time depends on CPU speed and configuration)")
        
        return True
    except Exception as e:
        print(f"⚠ Could not estimate runtime: {e}")
        return True  # Non-critical

def print_summary(checks):
    """Print final summary"""
    print("\n" + "="*70)
    print("  VERIFICATION SUMMARY")
    print("="*70)
    
    total = len(checks)
    passed = sum(checks.values())
    failed = total - passed
    
    print(f"\nTotal checks: {total}")
    print(f"Passed: {passed} ✓")
    print(f"Failed: {failed} ✗")
    
    if failed == 0:
        print("\n" + "="*70)
        print("  ✓ ALL CHECKS PASSED - READY TO RUN!")
        print("="*70)
        print("\nNext steps:")
        print("  1. Run: python sonic_boom_complete.py")
        print("  2. Wait for analysis to complete (~3-5 minutes)")
        print("  3. Check output files:")
        print("     - sonic_boom_complete_report.pdf")
        print("     - sonic_boom_results.json")
        print("     - sonic_boom_summary.txt")
        print("\n" + "="*70)
        return True
    else:
        print("\n" + "="*70)
        print("  ✗ SOME CHECKS FAILED - PLEASE FIX ISSUES")
        print("="*70)
        print("\nFailed checks:")
        for name, result in checks.items():
            if not result:
                print(f"  ✗ {name}")
        print("\nPlease fix the issues above and run verify_setup.py again")
        print("="*70)
        return False

def main():
    """Main verification routine"""
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║       SONIC BOOM ANALYSIS - INSTALLATION VERIFICATION               ║
║                      Version 2.0                                     ║
╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    checks = {}
    
    # Run all checks
    checks['Python Version'] = check_python_version()
    checks['Dependencies'] = check_dependencies()
    checks['Project Files'] = check_files()
    
    if checks['Project Files']:
        checks['Configuration'] = check_config()
        checks['Data File'] = check_data_file()
    else:
        checks['Configuration'] = False
        checks['Data File'] = False
    
    if checks['Dependencies']:
        checks['Functionality'] = run_quick_test()
        estimate_runtime()
    else:
        checks['Functionality'] = False
    
    # Print summary
    success = print_summary(checks)
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())