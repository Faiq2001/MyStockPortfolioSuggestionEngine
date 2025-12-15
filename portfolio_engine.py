"""
Portfolio Engine
Handles portfolio allocation, value calculation, and stock price fetching
"""

from yahooquery import Ticker
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Tuple
import time


class PortfolioEngine:
    def __init__(self):
        self.min_investment = 5000.0
        
    def validate_investment_amount(self, amount: float) -> Tuple[bool, str]:
        """
        Validate investment amount
        
        Args:
            amount: Investment amount in USD
            
        Returns:
            Tuple of (is_valid, message)
        """
        if amount < self.min_investment:
            return False, f"Minimum investment is ${self.min_investment:,.2f} USD"
        return True, "Valid investment amount"
    
    def allocate_funds(self, stocks: List[str], total_amount: float) -> Dict[str, float]:
        """
        Allocate funds equally among selected stocks
        
        Args:
            stocks: List of stock tickers
            total_amount: Total investment amount
            
        Returns:
            Dictionary mapping stock tickers to allocated amounts
        """
        if not stocks:
            return {}
        
        num_stocks = len(stocks)
        allocation_per_stock = total_amount / num_stocks
        
        allocation = {}
        for stock in stocks:
            allocation[stock] = round(allocation_per_stock, 2)
        
        # Adjust for rounding errors
        total_allocated = sum(allocation.values())
        if total_allocated != total_amount:
            difference = total_amount - total_allocated
            # Add difference to first stock
            allocation[stocks[0]] = round(allocation[stocks[0]] + difference, 2)
        
        return allocation
    
    def suggest_optimal_investment(self, stocks: List[str], target_amount: float, prices: Dict[str, float]) -> Dict:
        """
        Suggest optimal investment amount to minimize leftover cash
        This is an extra feature that helps users invest efficiently
        
        Args:
            stocks: List of stock tickers
            target_amount: User's desired investment amount
            prices: Current stock prices
            
        Returns:
            Dictionary with suggested amount, leftover cash, and details
        """
        if not stocks or not prices:
            return {
                "suggested_amount": target_amount,
                "leftover_cash": 0.0,
                "efficiency": 100.0,
                "details": {}
            }
        
        # Enforce minimum investment for suggestions
        effective_target = max(target_amount, self.min_investment)
        adjusted_for_minimum = target_amount < self.min_investment
        
        # Calculate how many whole shares we can buy with effective target amount
        allocation = self.allocate_funds(stocks, effective_target)
        shares = self.calculate_shares(allocation, prices)
        actual_invested = self.calculate_portfolio_value(shares, prices)
        leftover = effective_target - actual_invested
        
        # Try to find a better amount that minimizes leftover
        # Strategy: Search both upward and downward from target to reduce leftover cash
        best_amount = effective_target
        best_leftover = leftover
        best_efficiency = (actual_invested / effective_target * 100) if effective_target > 0 else 0
        
        # Build increments list for search (both directions)
        max_extra = max(500, min(effective_target * 0.2, 2000))  # cap the search space
        base_increments = [1000, 500, 250, 200, 150, 100, 75, 50, 25, 10, 5, 1]
        if max_extra > max(base_increments):
            base_increments.insert(0, int(max_extra))
        increments = sorted(set(base_increments), reverse=True)

        # Evaluate candidate amounts both above and below target
        for direction in [1, -1]:
            for inc in increments:
                test_amount = effective_target + direction * inc
                # Always respect minimum investment
                if test_amount < self.min_investment:
                    continue  # skip non-positive amounts
                test_allocation = self.allocate_funds(stocks, test_amount)
                test_shares = self.calculate_shares(test_allocation, prices)
                test_invested = self.calculate_portfolio_value(test_shares, prices)
                test_leftover = test_amount - test_invested
                # We only consider scenarios where we don't exceed the budget (leftover >= 0)
                if test_leftover < 0:
                    continue
                test_efficiency = (test_invested / test_amount * 100) if test_amount > 0 else 0
                
                # Decision criteria:
                # 1) Smaller leftover is better
                # 2) If leftover ties, pick amount closest to the target (effective target)
                # 3) If still tied, pick higher efficiency
                is_better = False
                if test_leftover < best_leftover:
                    is_better = True
                elif test_leftover == best_leftover:
                    if abs(test_amount - effective_target) < abs(best_amount - effective_target):
                        is_better = True
                    elif abs(test_amount - effective_target) == abs(best_amount - effective_target):
                        if test_efficiency > best_efficiency:
                            is_better = True
                
                if is_better:
                    best_amount = test_amount
                    best_leftover = test_leftover
                    best_efficiency = test_efficiency
        
        # Calculate details for suggested amount
        suggested_allocation = self.allocate_funds(stocks, best_amount)
        suggested_shares = self.calculate_shares(suggested_allocation, prices)
        suggested_invested = self.calculate_portfolio_value(suggested_shares, prices)
        
        details = {}
        for stock in stocks:
            details[stock] = {
                "allocation": suggested_allocation.get(stock, 0),
                "shares": suggested_shares.get(stock, 0),
                "value": suggested_shares.get(stock, 0) * prices.get(stock, 0),
                "leftover": suggested_allocation.get(stock, 0) - (suggested_shares.get(stock, 0) * prices.get(stock, 0))
            }
        
        return {
            "suggested_amount": round(best_amount, 2),
            "leftover_cash": round(best_leftover, 2),
            "efficiency": round(best_efficiency, 2),
            "actual_invested": round(suggested_invested, 2),
            "details": details,
            "original_amount": target_amount,
            "original_leftover": round(leftover, 2)
        }
    
    def get_current_price(self, ticker: str) -> float:
        """
        Get current stock price using yahooquery library
        
        Args:
            ticker: Stock ticker symbol
            
        Returns:
            Current price or 0.0 if error
        """
        try:
            stock = Ticker(ticker)
            
            # Method 1: Try to get price from price data (most reliable)
            price_data = stock.price
            if price_data and ticker in price_data:
                info = price_data[ticker]
                if isinstance(info, dict):
                    # Try different price fields in order of preference
                    # During market hours: regularMarketPrice or currentPrice
                    # After hours: postMarketPrice, preMarketPrice, or regularMarketPreviousClose
                    price_keys = [
                        'regularMarketPrice',      # Current market price (during trading hours)
                        'currentPrice',            # Current price
                        'postMarketPrice',         # After-hours price
                        'preMarketPrice',          # Pre-market price
                        'regularMarketPreviousClose'  # Previous day's close (always available)
                    ]
                    for key in price_keys:
                        if key in info and info[key] is not None:
                            price = float(info[key])
                            if price > 0:
                                return price
            
            # Method 2: Try to get from history
            hist = stock.history(period='5d')
            if not hist.empty and 'close' in hist.columns:
                price = float(hist['close'].iloc[-1])
                if price > 0:
                    return price
            
            return 0.0
        except Exception as e:
            print(f"Error fetching price for {ticker}: {e}")
            return 0.0
    
    def get_current_prices(self, tickers: List[str]) -> Dict[str, float]:
        """
        Get current prices for multiple stocks using yahooquery
        This is more efficient as it can fetch multiple tickers at once
        
        Args:
            tickers: List of stock tickers
            
        Returns:
            Dictionary mapping tickers to current prices
        """
        prices = {}
        try:
            # yahooquery can handle multiple tickers efficiently
            stock = Ticker(' '.join(tickers))
            price_data = stock.price
            
            if price_data:
                for ticker in tickers:
                    if ticker in price_data:
                        info = price_data[ticker]
                        if isinstance(info, dict):
                            # Try different price fields in order of preference
                            price_keys = [
                                'regularMarketPrice',      # Current market price (during trading hours)
                                'currentPrice',            # Current price
                                'postMarketPrice',         # After-hours price
                                'preMarketPrice',          # Pre-market price
                                'regularMarketPreviousClose'  # Previous day's close (always available)
                            ]
                            for key in price_keys:
                                if key in info and info[key] is not None:
                                    price = float(info[key])
                                    if price > 0:
                                        prices[ticker] = price
                                        break
                    
                    # If not found in price_data, try individual fetch
                    if ticker not in prices:
                        prices[ticker] = self.get_current_price(ticker)
                        time.sleep(0.5)  # Small delay between individual fetches
        except Exception as e:
            print(f"Error fetching prices for multiple tickers: {e}")
            # Fallback to individual fetches
            for ticker in tickers:
                if ticker not in prices:
                    prices[ticker] = self.get_current_price(ticker)
                    time.sleep(0.5)
        
        return prices
    
    def calculate_shares(self, allocation: Dict[str, float], prices: Dict[str, float]) -> Dict[str, int]:
        """
        Calculate number of shares for each stock
        
        Args:
            allocation: Dictionary of stock to allocated amount
            prices: Dictionary of stock to current price
            
        Returns:
            Dictionary mapping stocks to number of shares
        """
        shares = {}
        for stock, amount in allocation.items():
            price = prices.get(stock, 0.0)
            if price > 0:
                shares[stock] = int(amount / price)
            else:
                shares[stock] = 0
        return shares
    
    def calculate_portfolio_value(self, shares: Dict[str, int], prices: Dict[str, float]) -> float:
        """
        Calculate total portfolio value
        
        Args:
            shares: Dictionary of stock to number of shares
            prices: Dictionary of stock to current price
            
        Returns:
            Total portfolio value
        """
        total_value = 0.0
        for stock, num_shares in shares.items():
            price = prices.get(stock, 0.0)
            total_value += num_shares * price
        return round(total_value, 2)
    
    def get_historical_price(self, ticker: str, target_date: datetime) -> float:
        """
        Get historical stock price for a specific date
        
        Args:
            ticker: Stock ticker symbol
            target_date: Date to get price for
            
        Returns:
            Historical price or 0.0 if error
        """
        try:
            stock = Ticker(ticker)
            target_date_only = target_date.date()
            
            # Get last 5 days of history (this works reliably)
            hist = stock.history(period='5d')
            
            if not hist.empty and 'close' in hist.columns:
                # Build a dictionary of date -> price for easier lookup
                date_price_map = {}
                
                for idx, row in hist.iterrows():
                    # Handle MultiIndex (symbol, date) or single date index
                    if isinstance(idx, tuple):
                        hist_date = idx[1]
                    else:
                        hist_date = idx
                    
                    # Convert to date - handle both datetime.date and datetime.datetime
                    from datetime import date as date_type
                    if isinstance(hist_date, date_type):
                        hist_date_only = hist_date
                    elif isinstance(hist_date, datetime):
                        hist_date_only = hist_date.date()
                    elif isinstance(hist_date, pd.Timestamp):
                        hist_date_only = hist_date.date()
                    elif hasattr(hist_date, 'date'):
                        hist_date_only = hist_date.date()
                    else:
                        continue
                    
                    price = float(row['close'])
                    if price > 0:
                        date_price_map[hist_date_only] = price
                
                # Try exact match first
                if target_date_only in date_price_map:
                    return date_price_map[target_date_only]
                
                # If no exact match, find the closest date <= target_date
                # (This handles weekends/holidays - use most recent trading day)
                # Convert all to date objects for comparison
                available_dates = []
                for d in date_price_map.keys():
                    if isinstance(d, datetime):
                        d_date = d.date()
                    else:
                        d_date = d
                    if d_date <= target_date_only:
                        available_dates.append((d_date, date_price_map[d]))
                
                if available_dates:
                    # Sort by date (most recent first)
                    available_dates.sort(key=lambda x: x[0], reverse=True)
                    return available_dates[0][1]
                
                # If all dates are after target, use earliest available
                if date_price_map:
                    # Convert all to comparable dates
                    date_list = []
                    for d in date_price_map.keys():
                        if isinstance(d, datetime):
                            date_list.append((d.date(), date_price_map[d]))
                        else:
                            date_list.append((d, date_price_map[d]))
                    earliest_date = min(date_list, key=lambda x: x[0])
                    return earliest_date[1]
            
            return 0.0
        except Exception as e:
            print(f"Error fetching historical price for {ticker} on {target_date}: {e}")
            return 0.0
    
    def get_historical_prices(self, tickers: List[str], date: datetime) -> Dict[str, float]:
        """
        Get historical prices for multiple stocks on a specific date
        
        Args:
            tickers: List of stock tickers
            date: Date to get prices for
            
        Returns:
            Dictionary mapping tickers to historical prices
        """
        prices = {}
        for ticker in tickers:
            prices[ticker] = self.get_historical_price(ticker, date)
            time.sleep(0.3)  # Small delay to avoid rate limiting
        return prices
    
    def calculate_portfolio_value_for_date(self, shares: Dict[str, int], date: datetime) -> float:
        """
        Calculate portfolio value for a specific historical date
        
        Args:
            shares: Dictionary of stock to number of shares
            date: Date to calculate value for
            
        Returns:
            Portfolio value on that date
        """
        tickers = list(shares.keys())
        prices = self.get_historical_prices(tickers, date)
        return self.calculate_portfolio_value(shares, prices)
    
    def get_stock_info(self, ticker: str) -> Dict:
        """
        Get stock information using yahooquery
        
        Args:
            ticker: Stock ticker symbol
            
        Returns:
            Dictionary with stock information
        """
        try:
            stock = Ticker(ticker)
            price_data = stock.price
            
            if price_data and ticker in price_data:
                info = price_data[ticker]
                if isinstance(info, dict):
                    return {
                        "name": info.get("longName", info.get("shortName", ticker)),
                        "sector": "N/A",  # yahooquery price doesn't include sector
                        "industry": "N/A",  # yahooquery price doesn't include industry
                        "market_cap": info.get("marketCap", 0)
                    }
            
            return {
                "name": ticker,
                "sector": "N/A",
                "industry": "N/A",
                "market_cap": 0
            }
        except Exception as e:
            print(f"Error fetching info for {ticker}: {e}")
            return {
                "name": ticker,
                "sector": "N/A",
                "industry": "N/A",
                "market_cap": 0
            }

