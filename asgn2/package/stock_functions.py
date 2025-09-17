"""
Simple Stock Analysis Functions
This file contains basic functions for stock market analysis
Each function is simple and easy to understand for beginners
"""

import pandas as pd  # Import pandas for working with data tables and dataframes
import numpy as np   # Import numpy for mathematical calculations and array operations
import yfinance as yf  # Import yfinance for downloading stock data from Yahoo Finance

def get_stock_data(symbol, period="1y"):
    """
    Download stock data from Yahoo Finance
    
    Args:
        symbol (str): Stock symbol like 'AAPL' for Apple
        period (str): Time period like '1y' for 1 year
    
    Returns:
        pandas.DataFrame: Stock data with prices and dates
    """
    try:  # Try to download the data, catch any errors
        # Create a ticker object for the stock symbol
        ticker = yf.Ticker(symbol)  # Create yfinance Ticker object for the stock symbol
        
        # Download historical data for the specified period
        data = ticker.history(period=period)  # Download stock data for the specified time period
        
        # Check if we got any data
        if data.empty:  # If no data was downloaded
            raise ValueError(f"No data found for {symbol}")  # Raise error with clear message
        
        # Return the data
        return data  # Return the downloaded stock data
        
    except Exception as e:  # Catch any error that occurs
        # If something goes wrong, raise an error with a clear message
        raise Exception(f"Error getting data for {symbol}: {str(e)}")  # Raise error with details

def calculate_sma(prices, window):
    """
    Calculate Simple Moving Average (SMA)
    
    Args:
        prices (pandas.Series): Stock prices
        window (int): Number of days to average
    
    Returns:
        pandas.Series: Moving average values
    """
    # Use pandas rolling mean function to calculate moving average
    # This takes the average of the last 'window' number of prices
    sma = prices.rolling(window=window).mean()  # Calculate rolling mean with specified window size
    
    return sma  # Return the moving average series

def calculate_daily_returns(prices):
    """
    Calculate daily percentage returns
    
    Args:
        prices (pandas.Series): Stock prices
    
    Returns:
        pandas.Series: Daily returns as percentages
    """
    # Calculate percentage change from one day to the next
    # pct_change() gives decimal, multiply by 100 for percentage
    returns = prices.pct_change() * 100  # Calculate percentage change and convert to percentage
    
    return returns  # Return the daily returns series

def analyze_runs(prices):
    """
    Find upward and downward price runs
    
    Args:
        prices (pandas.Series): Stock prices
    
    Returns:
        dict: Dictionary with run statistics
    """
    # Calculate daily price changes
    changes = prices.diff()  # Calculate difference between consecutive prices
    
    # Count upward days (positive changes)
    upward_days = (changes > 0).sum()  # Count how many days had positive price changes
    
    # Count downward days (negative changes)
    downward_days = (changes < 0).sum()  # Count how many days had negative price changes
    
    # Find longest upward streak
    upward_streak = 0  # Initialize longest upward streak counter
    current_streak = 0  # Initialize current streak counter
    for change in changes:  # Loop through each day's price change
        if change > 0:  # If price went up
            current_streak += 1  # Increment current streak
            upward_streak = max(upward_streak, current_streak)  # Update longest streak if needed
        else:  # If price went down or stayed same
            current_streak = 0  # Reset current streak
    
    # Find longest downward streak
    downward_streak = 0  # Initialize longest downward streak counter
    current_streak = 0  # Initialize current streak counter
    for change in changes:  # Loop through each day's price change
        if change < 0:  # If price went down
            current_streak += 1  # Increment current streak
            downward_streak = max(downward_streak, current_streak)  # Update longest streak if needed
        else:  # If price went up or stayed same
            current_streak = 0  # Reset current streak
    
    # Return all the statistics in a dictionary
    return {  # Return dictionary with all calculated statistics
        'upward_days': upward_days,  # Total number of upward days
        'downward_days': downward_days,  # Total number of downward days
        'longest_upward_streak': upward_streak,  # Longest consecutive upward days
        'longest_downward_streak': downward_streak  # Longest consecutive downward days
    }

def calculate_max_profit(prices):
    """
    Calculate maximum possible profit from buying and selling
    
    Args:
        prices (pandas.Series): Stock prices
    
    Returns:
        float: Maximum possible profit
    """
    # Convert prices to a list for easier processing
    price_list = prices.tolist()  # Convert pandas Series to Python list
    
    # If we have less than 2 prices, we can't make any profit
    if len(price_list) < 2:  # Need at least 2 days to buy and sell
        return 0.0  # Return zero profit if insufficient data
    
    total_profit = 0.0  # Initialize total profit counter
    
    # Go through each day
    for i in range(len(price_list) - 1):  # Loop through all days except the last one
        # If tomorrow's price is higher than today's, buy today and sell tomorrow
        if price_list[i] < price_list[i + 1]:  # If price will increase tomorrow
            profit = price_list[i + 1] - price_list[i]  # Calculate profit from this transaction
            total_profit += profit  # Add this profit to total
    
    return total_profit  # Return the total maximum possible profit

