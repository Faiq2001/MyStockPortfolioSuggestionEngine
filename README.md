# Stock Portfolio Suggestion Engine

A Python-based stock portfolio suggestion engine that helps users create investment portfolios based on different investment strategies.

## Features

- **Investment Strategy Selection**: Choose from 5 different strategies:
  - Ethical Investing
  - Growth Investing
  - Index Investing
  - Quality Investing
  - Value Investing

- **Real-time Stock Data**: Fetches up-to-the-second stock prices using yfinance API

- **Portfolio Allocation**: Automatically divides investment amount among selected stocks/ETFs

- **Portfolio Tracking**: 
  - Current portfolio value
  - Weekly trend (5-day history)
  - Visual charts and graphs

## Setup Instructions

**For detailed setup instructions, please see `TEST_CASES.md`**

Quick Start:
1. Install Python 3.8 or higher
2. Install required packages: `pip install -r requirements.txt`
3. Run the application: `python3 -m streamlit run app.py`
4. Open browser to http://localhost:8501

## Project Structure

```
.
├── app.py                 # Main Streamlit application
├── portfolio_engine.py    # Core portfolio logic
├── strategy_mapper.py     # Investment strategy mappings
├── data_manager.py        # Data persistence and history tracking
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Investment Strategies

Each strategy maps to specific stocks/ETFs:

- **Index Investing**: VTI, IXUS, ILTB
- **Ethical Investing**: AAPL, ADBE, NSRGY
- **Growth Investing**: MSFT, GOOGL, AMZN
- **Quality Investing**: JNJ, PG, KO
- **Value Investing**: BRK.B, JPM, WMT

## Minimum Investment

$5,000 USD

## Test Cases

**Detailed test cases and setup instructions are in `TEST_CASES.md` (separate document, not in code)**

The test cases document includes:
- Complete setup instructions
- 10 detailed test cases covering all functionalities
- Step-by-step instructions for graders
- Expected results and verification steps

