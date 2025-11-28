"""
Portfolio Optimization Engine
Implements Modern Portfolio Theory using scipy optimization
"""

import yfinance as yf
import pandas as pd
import numpy as np
from scipy.optimize import minimize
import matplotlib.pyplot as plt

class PortfolioOptimizer:
    """Main portfolio optimization class"""
    
    def __init__(self, tickers, start_date, end_date):
        """
        Initialize portfolio optimizer
        
        Args:
            tickers: List of stock ticker symbols
            start_date: Start date for historical data (YYYY-MM-DD)
            end_date: End date for historical data (YYYY-MM-DD)
        """
        self.tickers = tickers
        self.start_date = start_date
        self.end_date = end_date
        self.prices = None
        self.returns = None
        
    def fetch_data(self):
        """Download historical price data"""
        print(f"Downloading data for {self.tickers}...")
        # Your code here
        pass

if __name__ == "__main__":
    # Test your code
    tickers = ['AAPL', 'MSFT', 'GOOGL']
    optimizer = PortfolioOptimizer(tickers, '2023-01-01', '2024-01-01')
    print("Portfolio Optimizer initialized!")