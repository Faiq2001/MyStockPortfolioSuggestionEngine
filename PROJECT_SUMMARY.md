# Project Summary: Stock Portfolio Suggestion Engine

## Overview

This project implements a comprehensive stock portfolio suggestion engine that helps users create investment portfolios based on different investment strategies. The system uses real-time stock data, provides portfolio allocation, and tracks portfolio performance over time.

## Research Summary

Based on internet research, the following best practices and libraries were identified and implemented:

### Key Libraries Used:
1. **yfinance** - For real-time stock price data (Yahoo Finance API)
2. **Streamlit** - For modern, interactive web UI
3. **pandas** - For data manipulation and analysis
4. **plotly** - For interactive charts and visualizations
5. **pypfopt** - Available for advanced portfolio optimization (included but not required for basic functionality)

### Best Practices Implemented:
- Modular code structure (separate files for different concerns)
- Real-time data fetching with error handling
- Data persistence for portfolio history
- User-friendly interface with validation
- Comprehensive test cases

## Project Structure

```
.
├── app.py                 # Main Streamlit application (UI)
├── portfolio_engine.py    # Core portfolio logic (allocation, price fetching)
├── strategy_mapper.py     # Investment strategy to stocks/ETFs mapping
├── data_manager.py        # Data persistence and history tracking
├── requirements.txt       # Python dependencies
├── README.md             # Setup and usage instructions
├── TEST_CASES.md         # Detailed test case documentation
├── PROJECT_SUMMARY.md    # This file
└── .gitignore           # Git ignore file
```

## Features Implemented

### ✅ Core Requirements

1. **Investment Amount Input**
   - Minimum $5,000 USD validation
   - User-friendly input with real-time validation

2. **Investment Strategy Selection**
   - 5 strategies available: Ethical, Growth, Index, Quality, Value
   - User can select 1 or 2 strategies
   - Validation for strategy selection

3. **Stock/ETF Mapping**
   - Each strategy maps to at least 3 stocks/ETFs:
     - **Index Investing**: VTI, IXUS, ILTB
     - **Ethical Investing**: AAPL, ADBE, NSRGY
     - **Growth Investing**: MSFT, GOOGL, AMZN
     - **Quality Investing**: JNJ, PG, KO
     - **Value Investing**: BRK.B, JPM, WMT

4. **Portfolio Allocation**
   - Equal division of funds among selected stocks
   - Automatic calculation of number of shares
   - Handles rounding errors

5. **Real-time Portfolio Value**
   - Fetches current stock prices via yfinance
   - Calculates total portfolio value
   - Shows gain/loss metrics
   - Refresh functionality for updated prices

6. **Weekly Trend (5-Day History)**
   - Tracks portfolio value over 5 days
   - Displays history table
   - Interactive line chart showing trend
   - Data persisted in JSON file

### ✅ Additional Features

1. **Interactive Visualizations**
   - Pie chart for fund allocation
   - Bar chart for current values by stock
   - Line chart for portfolio value trend

2. **Portfolio Information Display**
   - Detailed breakdown table
   - Stock descriptions
   - Current prices and shares
   - Gain/loss calculations

3. **User Experience Enhancements**
   - Clean, modern UI with Streamlit
   - Real-time validation feedback
   - Loading indicators
   - Success/error messages
   - Ability to create new portfolios

## Technical Implementation

### Architecture

The project follows a modular architecture:

- **app.py**: Handles UI, user interactions, and display logic
- **portfolio_engine.py**: Core business logic for portfolio calculations
- **strategy_mapper.py**: Strategy-to-stocks mapping configuration
- **data_manager.py**: Data persistence layer for portfolio history

### Key Algorithms

1. **Fund Allocation**: Equal division algorithm with rounding error correction
2. **Share Calculation**: `shares = floor(allocated_amount / current_price)`
3. **Portfolio Value**: `sum(shares × current_price)` for all stocks
4. **History Tracking**: JSON-based persistence with date-based entries

### Data Flow

1. User inputs investment amount and selects strategies
2. System validates inputs
3. Stocks are retrieved based on selected strategies
4. Funds are allocated equally among stocks
5. Current prices are fetched from yfinance
6. Shares are calculated for each stock
7. Portfolio value is calculated
8. Data is saved to history
9. Results are displayed with visualizations

## Testing

Comprehensive test cases are documented in `TEST_CASES.md`:
- 10 detailed test cases covering all major functionality
- Edge cases and validation scenarios
- Step-by-step instructions for graders

## Setup and Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Run application: `streamlit run app.py`
3. Open browser to displayed URL
4. Follow on-screen instructions

## Future Enhancements (Optional)

Potential improvements that could be added:
- Advanced portfolio optimization (using PyPortfolioOpt)
- Risk analysis and metrics (Sharpe ratio, beta, etc.)
- Email notifications for portfolio changes
- Multiple portfolio management
- Export portfolio data to CSV/Excel
- Historical backtesting
- Dividend tracking
- Tax calculations

## Challenges Addressed

1. **Real-time Data Fetching**: Implemented robust error handling for API calls
2. **Data Persistence**: JSON-based storage for portfolio history
3. **UI/UX**: Streamlit provides modern, responsive interface
4. **Validation**: Comprehensive input validation at multiple levels
5. **Visualization**: Interactive charts using Plotly

## Compliance with Requirements

✅ Python-based implementation
✅ Minimum $5,000 investment validation
✅ 1-2 strategy selection
✅ At least 3 stocks/ETFs per strategy
✅ Real-time portfolio value
✅ 5-day history tracking
✅ User-friendly UI
✅ Comprehensive test cases
✅ Setup instructions provided

## Group Collaboration Notes

This codebase is structured to support group collaboration:
- Modular design allows different team members to work on different components
- Clear separation of concerns
- Well-documented code
- Easy to extend with additional features

