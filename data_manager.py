"""
Data Manager
Handles data persistence for portfolio history
"""

import json
import os
import time
from datetime import datetime, timedelta
from typing import Dict, List
import pandas as pd


class DataManager:
    def __init__(self, data_file: str = "portfolio_history.json"):
        self.data_file = data_file
        self.max_history_days = 5
        
    def load_history(self) -> Dict:
        """Load portfolio history from file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading history: {e}")
                return {}
        return {}
    
    def save_history(self, history: Dict):
        """Save portfolio history to file"""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(history, f, indent=2)
        except Exception as e:
            print(f"Error saving history: {e}")
    
    def add_portfolio_value(self, portfolio_id: str, value: float, date: str = None):
        """
        Add portfolio value to history
        
        Args:
            portfolio_id: Unique identifier for the portfolio
            value: Portfolio value
            date: Date string (YYYY-MM-DD), defaults to today
        """
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        history = self.load_history()
        
        if portfolio_id not in history:
            history[portfolio_id] = {
                "created": date,
                "values": []
            }
        
        # Check if value for this date already exists
        existing_entry = None
        for entry in history[portfolio_id]["values"]:
            if entry["date"] == date:
                existing_entry = entry
                break
        
        if existing_entry:
            existing_entry["value"] = value
            existing_entry["timestamp"] = datetime.now().isoformat()
        else:
            history[portfolio_id]["values"].append({
                "date": date,
                "value": value,
                "timestamp": datetime.now().isoformat()
            })
        
        # Keep only last 5 days
        history[portfolio_id]["values"] = sorted(
            history[portfolio_id]["values"],
            key=lambda x: x["date"],
            reverse=True
        )[:self.max_history_days]
        
        self.save_history(history)
    
    def get_portfolio_history(self, portfolio_id: str) -> List[Dict]:
        """
        Get portfolio value history
        
        Args:
            portfolio_id: Unique identifier for the portfolio
            
        Returns:
            List of value entries sorted by date
        """
        history = self.load_history()
        if portfolio_id in history:
            return sorted(
                history[portfolio_id]["values"],
                key=lambda x: x["date"]
            )
        return []
    
    def get_portfolio_history_df(self, portfolio_id: str) -> pd.DataFrame:
        """
        Get portfolio history as pandas DataFrame
        
        Args:
            portfolio_id: Unique identifier for the portfolio
            
        Returns:
            DataFrame with date and value columns
        """
        history_list = self.get_portfolio_history(portfolio_id)
        if not history_list:
            return pd.DataFrame(columns=["date", "value"])
        
        df = pd.DataFrame(history_list)
        df["date"] = pd.to_datetime(df["date"])
        return df[["date", "value"]]
    
    def create_portfolio_id(self, strategies: List[str], amount: float) -> str:
        """
        Create a unique portfolio ID based on strategies and amount
        Note: This ID does NOT include date, so same portfolio can be tracked over multiple days
        
        Args:
            strategies: List of selected strategies
            amount: Investment amount
            
        Returns:
            Unique portfolio identifier
        """
        strategies_str = "_".join(sorted(strategies))
        amount_str = str(int(amount))
        # Remove date from ID so portfolio persists across days
        return f"{strategies_str}_{amount_str}"
    
    def get_all_portfolio_ids(self) -> List[str]:
        """Get list of all portfolio IDs in history"""
        history = self.load_history()
        return list(history.keys())
    
    def initialize_portfolio_history(self, portfolio_id: str, initial_value: float):
        """
        Initialize portfolio history with today's value
        This is called when a portfolio is first created
        
        Args:
            portfolio_id: Portfolio identifier
            initial_value: Initial portfolio value
        """
        today = datetime.now().strftime("%Y-%m-%d")
        self.add_portfolio_value(portfolio_id, initial_value, today)
    
    def backfill_portfolio_history(self, portfolio_id: str, portfolio_engine, shares: Dict[str, int], days: int = 4) -> int:
        """
        Backfill portfolio history for previous days (trading days only)
        Goes back up to 10 days to find 5 trading days
        
        Args:
            portfolio_id: Portfolio identifier
            portfolio_engine: PortfolioEngine instance
            shares: Dictionary of stock to number of shares
            days: Number of trading days to backfill (default 4, to get total of 5 days with today)
            
        Returns:
            Number of days successfully backfilled
        """
        history = self.load_history()
        
        # Check if portfolio already has history
        if portfolio_id in history and len(history[portfolio_id]["values"]) > 0:
            # Get existing dates
            existing_dates = {entry["date"] for entry in history[portfolio_id]["values"]}
        else:
            existing_dates = set()
        
        today = datetime.now()
        backfilled_count = 0
        days_checked = 0
        max_days_to_check = 10  # Go back up to 10 days to find trading days
        
        # Try to backfill for previous trading days
        i = 1
        while backfilled_count < days and days_checked < max_days_to_check:
            target_date = today - timedelta(days=i)
            date_str = target_date.strftime("%Y-%m-%d")
            days_checked += 1
            
            # Skip if we already have data for this date
            if date_str in existing_dates:
                i += 1
                continue
            
            # Skip weekends (Saturday=5, Sunday=6)
            if target_date.weekday() >= 5:
                i += 1
                continue
            
            try:
                # Calculate portfolio value for this date
                portfolio_value = portfolio_engine.calculate_portfolio_value_for_date(shares, target_date)
                
                if portfolio_value > 0:
                    # Add to history
                    self.add_portfolio_value(portfolio_id, portfolio_value, date_str)
                    backfilled_count += 1
                    time.sleep(0.5)  # Small delay between API calls
            except Exception as e:
                print(f"Error backfilling history for {date_str}: {e}")
            
            i += 1
        
        return backfilled_count

