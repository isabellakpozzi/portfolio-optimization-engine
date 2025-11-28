# Portfolio Optimization Engine

A Python tool implementing Modern Portfolio Theory to find optimal asset allocations along the efficient frontier.

## Features
- Fetches historical stock data using yfinance
- Calculates expected returns, volatility, and correlation matrices
- Optimizes portfolio weights using scipy to maximize Sharpe ratio
- Generates efficient frontier visualization
- Identifies maximum Sharpe ratio portfolio

## Technologies
- Python 3.10+
- NumPy & Pandas for numerical computation
- SciPy for optimization algorithms
- Matplotlib for visualization
- yfinance for market data

## Installation

1. Clone the repository:
```bash
git clone https://github.com/isabellakpozzi/portfolio_optimizer.git
cd portfolio_optimizer
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage
```python
python portfolio_optimizer.py
```

## Example Output
- Optimal portfolio weights
- Expected return and volatility
- Sharpe ratio
- Efficient frontier visualization

## Future Enhancements
- Risk parity allocation
- Black-Litterman model
- Transaction cost modeling
- Backtesting framework

## Author
Isabella Pozzi - [LinkedIn](https://linkedin.com/in/isabella-k-pozzi)