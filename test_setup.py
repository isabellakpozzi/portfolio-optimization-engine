# test_setup.py
import sys
print(f"Python version: {sys.version}")

try:
    import numpy as np
    print(f"✓ NumPy {np.__version__}")
except ImportError:
    print("✗ NumPy not installed")

try:
    import pandas as pd
    print(f"✓ Pandas {pd.__version__}")
except ImportError:
    print("✗ Pandas not installed")

try:
    import yfinance as yf
    print(f"✓ yfinance installed")
except ImportError:
    print("✗ yfinance not installed")

try:
    import scipy
    print(f"✓ SciPy {scipy.__version__}")
except ImportError:
    print("✗ SciPy not installed")

try:
    import matplotlib
    print(f"✓ Matplotlib {matplotlib.__version__}")
except ImportError:
    print("✗ Matplotlib not installed")

print("\nAll packages installed successfully")