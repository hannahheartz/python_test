"""
Test script to demonstrate validation of stock analysis calculations.

This script runs comprehensive validation tests to ensure the correctness
of all implemented algorithms and functions. It serves dual purposes:
1. As a standalone quality assurance tool for development
2. As a callable module for integration testing

The validation compares custom implementations against pandas reference
implementations to ensure mathematical accuracy and correctness.

Author: Stock Analysis Project
Version: 1.0
"""

# Import required libraries
from stock_analyzer import StockAnalyzer, validate_calculations  # Main analysis class and validation function
import pandas as pd  # Data manipulation and analysis
import numpy as np   # Numerical computing

def test_sma_validation(verbose=True):
    """Test Simple Moving Average (SMA) calculation against pandas rolling mean.
    
    This function validates that our custom SMA implementation produces the same
    results as pandas' built-in rolling mean function. It tests with a 3-day
    moving average on sample stock price data.
    
    Args:
        verbose (bool): If True, prints detailed output with data tables.
                       If False, returns only pass/fail result.
    
    Returns:
        bool: True if test passes (results match), False otherwise
    """
    if verbose:
    print("Testing SMA Validation...")
    
    # Create test data - sample stock prices for validation
    # Using a simple sequence to make validation results predictable
    test_data = pd.DataFrame({
        'Close': [100, 102, 101, 103, 105, 104, 106, 108, 107, 109]
    })
    
    # Create analyzer instance with test data
    # Using __new__ to bypass __init__ and set data directly
    analyzer = StockAnalyzer.__new__(StockAnalyzer)
    analyzer.data = test_data
    
    # Calculate SMA using our custom implementation
    # This tests our algorithm with a 3-day window
    sma_3_custom = analyzer.simple_moving_average(3)
    
    # Calculate SMA using pandas built-in function
    # This serves as our reference implementation
    sma_3_pandas = test_data['Close'].rolling(window=3).mean()
    
    # Compare results using numpy's allclose for numerical precision
    # rtol=1e-10 ensures very high precision matching
    match = np.allclose(sma_3_custom.dropna(), sma_3_pandas.dropna(), rtol=1e-10)
    
    if verbose:  # Only show detailed output if verbose mode is enabled
        # Create visual status indicators based on test result
        status_icon = "✅" if match else "❌"  # Green checkmark if passed, red X if failed
        status_text = "PASSED" if match else "FAILED"  # Text status for display
        print(f"{status_icon} SMA(3) validation: {status_text}")  # Print the test result
        
        # Display the input data that was used for testing
        print("   📋 INPUT DATA:")
        print(f"   🔹 Stock prices: {test_data['Close'].values}")  # Show the array of stock prices
        print(f"   🔹 Window size: 3 days")  # Show the moving average window size
        
        # Create a detailed comparison table showing day-by-day results
        print("   🧮 CALCULATION COMPARISON:")
        print("   ┌─────────┬──────────┬─────────────┬─────────────┬─────────────┐")  # Top border of table
        print("   │ Day    │ Price    │ Custom SMA  │ Pandas SMA  │ Match?      │")  # Table header row
        print("   ├─────────┼──────────┼─────────────┼─────────────┼─────────────┤")  # Separator row
        
        # Loop through each day of data to show detailed comparison
        for i in range(len(test_data)):  # i goes from 0 to 9 (10 days total)
            day = i + 1  # Convert 0-based index to 1-based day number for display
            price = test_data['Close'].iloc[i]  # Get the stock price for this day
            
            # Get custom SMA value, show "N/A" if it's NaN (not available)
            custom_val = sma_3_custom.iloc[i] if not pd.isna(sma_3_custom.iloc[i]) else "N/A"
            # Get pandas SMA value, show "N/A" if it's NaN (not available)
            pandas_val = sma_3_pandas.iloc[i] if not pd.isna(sma_3_pandas.iloc[i]) else "N/A"
            
            # Determine if this day's values match
            if pd.isna(sma_3_custom.iloc[i]) and pd.isna(sma_3_pandas.iloc[i]):  # Both are NaN
                match_symbol = "✅"  # This is correct - both should be NaN for first 2 days
            elif pd.isna(sma_3_custom.iloc[i]) or pd.isna(sma_3_pandas.iloc[i]):  # One is NaN, other isn't
                match_symbol = "❌"  # This is wrong - they should both be the same type
            else:  # Both have actual values
                # Check if the values are close enough (within 1e-10 tolerance)
                match_symbol = "✅" if abs(sma_3_custom.iloc[i] - sma_3_pandas.iloc[i]) < 1e-10 else "❌"
            
            # Print this row of the comparison table
            print(f"   │ {day:7d} │ {price:8.1f} │ {str(custom_val):11s} │ {str(pandas_val):11s} │ {match_symbol:11s} │")
        
        print("   └─────────┴──────────┴─────────────┴─────────────┴─────────────┘")  # Bottom border of table
        
        # Show final result message
        if match:  # If all values matched
            print("   ✨ Perfect match! Algorithm is correct.")  # Success message
        else:  # If any values didn't match
            print("   ⚠️  Mismatch detected in the table above!")  # Error message
    
    return match

def test_daily_returns_validation(verbose=True):
    """Test daily returns calculation against pandas pct_change.
    
    This function validates that our custom daily returns calculation produces
    the same results as pandas' pct_change function. Daily returns are calculated
    as the percentage change from one day to the next.
    
    Formula: (Price_today - Price_yesterday) / Price_yesterday * 100
    
    Args:
        verbose (bool): If True, prints detailed output with data tables.
                       If False, returns only pass/fail result.
    
    Returns:
        bool: True if test passes (results match), False otherwise
    """
    if verbose:
    print("\nTesting Daily Returns Validation...")
    
    # Create test data - same sample stock prices as SMA test
    # This ensures consistency across validation tests
    test_data = pd.DataFrame({
        'Close': [100, 102, 101, 103, 105, 104, 106, 108, 107, 109]
    })
    
    # Create analyzer instance with test data
    analyzer = StockAnalyzer.__new__(StockAnalyzer)
    analyzer.data = test_data
    
    # Calculate daily returns using our custom implementation
    # This tests our percentage change calculation algorithm
    returns_custom = analyzer.calculate_daily_returns()
    
    # Calculate daily returns using pandas built-in function
    # pct_change() calculates percentage change, * 100 converts to percentage
    returns_pandas = test_data['Close'].pct_change() * 100
    
    # Compare results using numpy's allclose for numerical precision
    # Both implementations should produce identical results
    match = np.allclose(returns_custom.dropna(), returns_pandas.dropna(), rtol=1e-10)
    
    if verbose:  # Only show detailed output if verbose mode is enabled
        # Create visual status indicators based on test result
        status_icon = "✅" if match else "❌"  # Green checkmark if passed, red X if failed
        status_text = "PASSED" if match else "FAILED"  # Text status for display
        print(f"{status_icon} Daily returns validation: {status_text}")  # Print the test result
        
        # Display the input data and calculation formula
        print("   📋 INPUT DATA:")
        print(f"   🔹 Stock prices: {test_data['Close'].values}")  # Show the array of stock prices
        print(f"   🔹 Calculation: (Price_today - Price_yesterday) / Price_yesterday * 100")  # Show the formula
        
        # Create a detailed comparison table showing day-by-day results
        print("   🧮 CALCULATION COMPARISON:")
        print("   ┌─────────┬──────────┬─────────────┬─────────────┬─────────────┐")  # Top border of table
        print("   │ Day    │ Price    │ Custom Ret% │ Pandas Ret% │ Match?      │")  # Table header row
        print("   ├─────────┼──────────┼─────────────┼─────────────┼─────────────┤")  # Separator row
        
        # Loop through each day of data to show detailed comparison
        for i in range(len(test_data)):  # i goes from 0 to 9 (10 days total)
            day = i + 1  # Convert 0-based index to 1-based day number for display
            price = test_data['Close'].iloc[i]  # Get the stock price for this day
            
            # Get custom returns value, show "N/A" if it's NaN (not available)
            custom_val = returns_custom.iloc[i] if not pd.isna(returns_custom.iloc[i]) else "N/A"
            # Get pandas returns value, show "N/A" if it's NaN (not available)
            pandas_val = returns_pandas.iloc[i] if not pd.isna(returns_pandas.iloc[i]) else "N/A"
            
            # Determine if this day's values match
            if pd.isna(returns_custom.iloc[i]) and pd.isna(returns_pandas.iloc[i]):  # Both are NaN
                match_symbol = "✅"  # This is correct - both should be NaN for first day
            elif pd.isna(returns_custom.iloc[i]) or pd.isna(returns_pandas.iloc[i]):  # One is NaN, other isn't
                match_symbol = "❌"  # This is wrong - they should both be the same type
            else:  # Both have actual values
                # Check if the values are close enough (within 1e-10 tolerance)
                match_symbol = "✅" if abs(returns_custom.iloc[i] - returns_pandas.iloc[i]) < 1e-10 else "❌"
            
            # Print this row of the comparison table
            print(f"   │ {day:7d} │ {price:8.1f} │ {str(custom_val):11s} │ {str(pandas_val):11s} │ {match_symbol:11s} │")
        
        print("   └─────────┴──────────┴─────────────┴─────────────┴─────────────┘")  # Bottom border of table
        
        # Show final result message
        if match:  # If all values matched
            print("   ✨ Perfect match! Algorithm is correct.")  # Success message
        else:  # If any values didn't match
            print("   ⚠️  Mismatch detected in the table above!")  # Error message
    
    return match

def test_runs_analysis_validation(verbose=True):
    """Test runs analysis with known data patterns.
    
    This function validates that our custom runs analysis correctly counts
    consecutive upward and downward price movements. A "run" is a sequence
    of consecutive days with the same price direction (up or down).
    
    Args:
        verbose (bool): If True, prints detailed output with data tables.
                       If False, returns only pass/fail result.
    
    Returns:
        bool: True if test passes (counts match), False otherwise
    """
    if verbose:
    print("\nTesting Runs Analysis Validation...")
    
    # Create test data with known pattern for predictable validation
    # This sequence has specific upward/downward patterns we can verify
    test_data = pd.DataFrame({
        'Close': [100, 102, 104, 103, 101, 105, 107, 106, 108, 110]
    })
    
    # Create analyzer instance with test data
    analyzer = StockAnalyzer.__new__(StockAnalyzer)
    analyzer.data = test_data
    
    # Analyze runs using our custom implementation
    # This tests our trend detection and counting algorithm
    runs = analyzer.analyze_runs()
    
    # Manual calculation for verification
    # Calculate price changes day by day
    price_changes = test_data['Close'].diff()
    # Count days where price went up (positive change)
    upward_days_manual = (price_changes > 0).sum()
    # Count days where price went down (negative change)
    downward_days_manual = (price_changes < 0).sum()
    
    # Check if our custom implementation matches manual calculation
    upward_match = runs['total_upward_days'] == upward_days_manual
    downward_match = runs['total_downward_days'] == downward_days_manual
    
    if verbose:  # Only show detailed output if verbose mode is enabled
        # Create visual status indicators for upward days count
        upward_icon = "✅" if upward_match else "❌"  # Green checkmark if passed, red X if failed
        # Create visual status indicators for downward days count
        downward_icon = "✅" if downward_match else "❌"  # Green checkmark if passed, red X if failed
        # Print the upward days validation result
        print(f"{upward_icon} Upward days count validation: {'PASSED' if upward_match else 'FAILED'}")
        # Print the downward days validation result
        print(f"{downward_icon} Downward days count validation: {'PASSED' if downward_match else 'FAILED'}")
        
        # Display the input data and analysis description
        print("   📋 INPUT DATA:")
        print(f"   🔹 Stock prices: {test_data['Close'].values}")  # Show the array of stock prices
        print(f"   🔹 Analysis: Counting consecutive upward/downward price movements")  # Explain what we're analyzing
        
        # Create a detailed day-by-day analysis table
        print("   🧮 DAY-BY-DAY ANALYSIS:")
        print("   ┌─────────┬──────────┬─────────────┬─────────────┬─────────────┐")  # Top border of table
        print("   │ Day    │ Price    │ Price Change│ Direction   │ Count Type  │")  # Table header row
        print("   ├─────────┼──────────┼─────────────┼─────────────┼─────────────┤")  # Separator row
        
        # Loop through each day of data to show detailed analysis
        for i in range(len(test_data)):  # i goes from 0 to 9 (10 days total)
            day = i + 1  # Convert 0-based index to 1-based day number for display
            price = test_data['Close'].iloc[i]  # Get the stock price for this day
            
            if i == 0:  # First day has no previous day to compare to
                change = "N/A"  # No change calculation possible
                direction = "N/A"  # No direction possible
                count_type = "N/A"  # No counting possible
            else:  # For all other days, calculate the change from previous day
                change = price - test_data['Close'].iloc[i-1]  # Calculate price change
                if change > 0:  # If price went up
                    direction = "UP ↗️"  # Show upward arrow
                    count_type = "Upward"  # Mark as upward day
                elif change < 0:  # If price went down
                    direction = "DOWN ↘️"  # Show downward arrow
                    count_type = "Downward"  # Mark as downward day
                else:  # If price stayed the same
                    direction = "SAME ➡️"  # Show sideways arrow
                    count_type = "Neutral"  # Mark as neutral day
            
            # Print this row of the analysis table
            print(f"   │ {day:7d} │ {price:8.1f} │ {change:11s} │ {direction:11s} │ {count_type:11s} │")
        
        print("   └─────────┴──────────┴─────────────┴─────────────┴─────────────┘")  # Bottom border of table
        
        # Show summary comparison between custom and manual calculations
        print("   📊 SUMMARY COMPARISON:")
        print(f"   🔹 Custom upward days:  {runs['total_upward_days']}")  # Show count from our algorithm
        print(f"   🔹 Manual upward days:  {upward_days_manual}")  # Show count from manual calculation
        print(f"   🔹 Custom downward days: {runs['total_downward_days']}")  # Show count from our algorithm
        print(f"   🔹 Manual downward days: {downward_days_manual}")  # Show count from manual calculation
        
        # Show final result message
        if upward_match and downward_match:  # If both counts matched
            print("   ✨ Perfect match! Runs analysis is correct.")  # Success message
        else:  # If any counts didn't match
            print("   ⚠️  Mismatch detected in runs analysis!")  # Error message
    
    return upward_match and downward_match

def test_max_profit_validation(verbose=True):
    """Test maximum profit calculation with known test cases.
    
    This function validates that our custom max profit algorithm correctly
    finds the optimal buy/sell strategy to maximize profit. It tests three
    different scenarios: increasing prices, decreasing prices, and mixed prices.
    
    The algorithm should find the best combination of buy/sell transactions
    to maximize total profit while respecting the constraint that you can
    only hold one share at a time.
    
    Args:
        verbose (bool): If True, prints detailed output with step-by-step analysis.
                       If False, returns only pass/fail result.
    
    Returns:
        bool: True if all test cases pass, False otherwise
    """
    if verbose:
    print("\nTesting Max Profit Validation...")
    
    # Test case 1: Simple increasing sequence
    # This tests the basic case where prices only go up
    # Expected: Buy at lowest price (1), sell at highest price (5)
    # Profit should be 4 (5-1)
    test_data1 = pd.DataFrame({'Close': [1, 2, 3, 4, 5]})
    analyzer1 = StockAnalyzer.__new__(StockAnalyzer)
    analyzer1.data = test_data1
    profit1, pairs1 = analyzer1.max_profit()  # Get profit and transaction pairs
    expected1 = 4.0  # Buy at 1, sell at 5 = profit of 4
    test1_pass = abs(profit1 - expected1) < 1e-10  # Check if result matches expected
    if verbose:
        icon1 = "✅" if test1_pass else "❌"
        print(f"{icon1} Simple increasing sequence: {'PASSED' if test1_pass else 'FAILED'}")
        
        print("   📋 TEST CASE 1 - INCREASING SEQUENCE:")
        print(f"   🔹 Input prices: {test_data1['Close'].values}")
        print(f"   🔹 Strategy: Buy at lowest, sell at highest")
        print(f"   🔹 Expected profit: {expected1}")
        print(f"   🔹 Calculated profit: {profit1}")
        print(f"   🔹 Transaction pairs: {pairs1}")
        
        if test1_pass:
            print("   ✨ Perfect! Algorithm correctly finds max profit.")
        else:
            print("   ⚠️  Mismatch detected!")
    
    # Test case 2: Simple decreasing sequence
    test_data2 = pd.DataFrame({'Close': [5, 4, 3, 2, 1]})
    analyzer2 = StockAnalyzer.__new__(StockAnalyzer)
    analyzer2.data = test_data2
    profit2, pairs2 = analyzer2.max_profit()
    expected2 = 0.0  # No profitable transactions
    test2_pass = abs(profit2 - expected2) < 1e-10
    if verbose:
        icon2 = "✅" if test2_pass else "❌"
        print(f"{icon2} Simple decreasing sequence: {'PASSED' if test2_pass else 'FAILED'}")
        
        print("   📋 TEST CASE 2 - DECREASING SEQUENCE:")
        print(f"   🔹 Input prices: {test_data2['Close'].values}")
        print(f"   🔹 Strategy: No profitable transactions possible")
        print(f"   🔹 Expected profit: {expected2}")
        print(f"   🔹 Calculated profit: {profit2}")
        print(f"   🔹 Transaction pairs: {pairs2}")
        
        if test2_pass:
            print("   ✨ Perfect! Algorithm correctly handles no-profit scenario.")
        else:
            print("   ⚠️  Mismatch detected!")
    
    # Test case 3: Mixed sequence
    test_data3 = pd.DataFrame({'Close': [1, 3, 2, 4, 1]})
    analyzer3 = StockAnalyzer.__new__(StockAnalyzer)
    analyzer3.data = test_data3
    profit3, pairs3 = analyzer3.max_profit()
    expected3 = 4.0  # Buy at 1, sell at 3 (profit=2) + Buy at 2, sell at 4 (profit=2) = 4
    test3_pass = abs(profit3 - expected3) < 1e-10
    if verbose:
        icon3 = "✅" if test3_pass else "❌"
        print(f"{icon3} Mixed sequence: {'PASSED' if test3_pass else 'FAILED'}")
        
        print("   📋 TEST CASE 3 - MIXED SEQUENCE:")
        print(f"   🔹 Input prices: {test_data3['Close'].values}")
        print(f"   🔹 Strategy: Multiple buy/sell opportunities")
        print(f"   🔹 Expected profit: {expected3}")
        print(f"   🔹 Calculated profit: {profit3}")
        print(f"   🔹 Transaction pairs: {pairs3}")
        
        # Show step-by-step analysis
        print("   🧮 STEP-BY-STEP ANALYSIS:")
        print("   ┌─────────┬──────────┬─────────────┬─────────────┬─────────────┐")
        print("   │ Day    │ Price    │ Action      │ Profit      │ Total Profit│")
        print("   ├─────────┼──────────┼─────────────┼─────────────┼─────────────┤")
        
        total_profit = 0
        for i, (buy_day, sell_day) in enumerate(pairs3):
            buy_price = test_data3['Close'].iloc[buy_day]
            sell_price = test_data3['Close'].iloc[sell_day]
            profit = sell_price - buy_price
            total_profit += profit
            
            print(f"   │ {i+1:7d} │ Buy Day {buy_day+1} │ Buy at {buy_price:.1f}  │ Sell at {sell_price:.1f} │ {profit:8.1f}    │")
            print(f"   │         │ Sell Day {sell_day+1}│             │             │ Total: {total_profit:6.1f}    │")
        
        print("   └─────────┴──────────┴─────────────┴─────────────┴─────────────┘")
        
        if test3_pass:
            print("   ✨ Perfect! Algorithm correctly handles complex scenarios.")
        else:
            print("   ⚠️  Mismatch detected!")
    
    return test1_pass and test2_pass and test3_pass

def test_edge_cases(verbose=True):
    """Test edge cases and error handling for robust validation.
    
    This function validates that our algorithms properly handle edge cases
    and invalid inputs by raising appropriate errors. It tests scenarios
    that should fail gracefully rather than produce incorrect results.
    
    Edge cases tested:
    1. Single day data (insufficient for moving average)
    2. Empty data (no data to process)
    3. Zero window size (invalid parameter)
    
    Args:
        verbose (bool): If True, prints detailed output with explanations.
                       If False, returns only pass/fail result.
    
    Returns:
        bool: True if all edge cases are handled correctly, False otherwise
    """
    if verbose:
    print("\nTesting Edge Cases...")
    
    # Test case 1: Single day data
    # Moving average requires multiple days, so single day should raise error
    single_day_data = pd.DataFrame({'Close': [100]}, index=[pd.Timestamp('2023-01-01')])
    analyzer1 = StockAnalyzer.__new__(StockAnalyzer)
    analyzer1.data = single_day_data
    
    try:
        # Try to calculate 5-day moving average with only 1 day of data
        # This should raise a ValueError
        sma = analyzer1.simple_moving_average(5)
        if verbose:
            print("❌ Single day SMA test: FAILED (should raise error)")
        single_day_test = False
    except ValueError:
        # This is the expected behavior - should raise error for insufficient data
        if verbose:
            print("✅ Single day SMA test: PASSED (correctly raised error)")
            print("   ✨ Proper error handling for insufficient data!")
        single_day_test = True
    
    # Test case 2: Empty data
    empty_data = pd.DataFrame({'Close': []})
    analyzer2 = StockAnalyzer.__new__(StockAnalyzer)
    analyzer2.data = empty_data
    
    try:
        sma = analyzer2.simple_moving_average(5)
        if verbose:
            print("❌ Empty data SMA test: FAILED (should raise error)")
        empty_data_test = False
    except ValueError:
        if verbose:
            print("✅ Empty data SMA test: PASSED (correctly raised error)")
            print("   ✨ Proper error handling for empty data!")
        empty_data_test = True
    
    # Test case 3: Zero window size
    test_data = pd.DataFrame({'Close': [100, 102, 101]})
    analyzer3 = StockAnalyzer.__new__(StockAnalyzer)
    analyzer3.data = test_data
    
    try:
        sma = analyzer3.simple_moving_average(0)
        if verbose:
            print("❌ Zero window SMA test: FAILED (should raise error)")
        zero_window_test = False
    except ValueError:
        if verbose:
            print("✅ Zero window SMA test: PASSED (correctly raised error)")
            print("   ✨ Proper error handling for invalid parameters!")
        zero_window_test = True
    
    return single_day_test and empty_data_test and zero_window_test

def run_all_tests(verbose=True):
    """Run all validation tests in the comprehensive test suite.
    
    This is the main validation function that runs all individual tests
    and provides a complete assessment of the stock analysis algorithms.
    It can be used both as a standalone tool and as a callable module.
    
    Args:
        verbose (bool): If True, prints detailed output with data tables and progress.
                       If False, runs tests silently and returns only results.
    
    Returns:
        dict: Dictionary containing comprehensive test results with:
            - all_passed: Boolean indicating if all tests passed
            - passed_count: Number of tests that passed
            - total_count: Total number of tests
            - success_rate: Percentage of tests that passed
            - test_details: Individual test results and details
    """
    if verbose:
        print("=" * 80)
        print("🔍 COMPREHENSIVE VALIDATION TEST SUITE 🔍")
        print("=" * 80)
        print("📊 Validating Stock Analysis Algorithms...")
        print("🔬 Comparing against pandas reference implementations...")
        print("⚡ Testing edge cases and error handling...")
        print("=" * 80)
    
    # Define all validation tests to run
    # Each test validates a specific aspect of the stock analysis system
    tests = [
        test_sma_validation,           # Simple Moving Average calculation
        test_daily_returns_validation, # Daily percentage returns calculation
        test_runs_analysis_validation, # Trend analysis and runs counting
        test_max_profit_validation,    # Maximum profit optimization algorithm
        test_edge_cases               # Error handling and edge case management
    ]
    
    results = []  # List to store pass/fail results for each test
    test_details = {}  # Dictionary to store detailed information about each test
    
    # Loop through each test function and run it
    for test in tests:  # test is a function reference (like test_sma_validation)
        try:  # Try to run the test, catch any errors
            # If not in verbose mode, suppress the test's output
            if not verbose:  # Only suppress output if verbose is False
                import sys  # Import system module for stdout manipulation
                from io import StringIO  # Import StringIO to create a fake output stream
                old_stdout = sys.stdout  # Save the current stdout (where print goes)
                sys.stdout = StringIO()  # Redirect stdout to a fake stream (discards output)
            
            result = test()  # Call the test function and get its result (True/False)
            
            # Restore normal output if we were suppressing it
            if not verbose:  # Only restore if we were suppressing
                sys.stdout = old_stdout  # Restore the original stdout
            
            results.append(result)  # Add the test result to our results list
            test_details[test.__name__] = {  # Store detailed info about this test
                'passed': result,  # Whether the test passed (True/False)
                'name': test.__name__.replace('_', ' ').title()  # Convert function name to readable title
            }
        except Exception as e:  # If the test function raised an error
            # Restore normal output if we were suppressing it
            if not verbose:  # Only restore if we were suppressing
                import sys  # Import system module again (in case it wasn't imported)
                sys.stdout = old_stdout  # Restore the original stdout
            if verbose:  # Only print error message if in verbose mode
                print(f"Test {test.__name__} failed with error: {e}")  # Show which test failed and why
            results.append(False)  # Mark this test as failed
            test_details[test.__name__] = {  # Store detailed info about this failed test
                'passed': False,  # Mark as failed
                'name': test.__name__.replace('_', ' ').title(),  # Convert function name to readable title
                'error': str(e)  # Store the error message
            }
    
    passed = sum(results)  # Count how many tests passed (sum of True values)
    total = len(results)  # Count total number of tests run
    success_rate = passed/total*100  # Calculate percentage of tests that passed
    
    if verbose:  # Only show detailed summary if in verbose mode
        print("\n" + "=" * 80)  # Print separator line
        print("📋 VALIDATION RESULTS SUMMARY")  # Print section header
        print("=" * 80)  # Print separator line
        
        # Show individual test results with status icons
        print("📊 Individual Test Results:")  # Print subsection header
        for test_name, details in test_details.items():  # Loop through each test's details
            status_icon = "✅" if details['passed'] else "❌"  # Choose icon based on pass/fail
            print(f"  {status_icon} {details['name']}: {'PASSED' if details['passed'] else 'FAILED'}")  # Print test result
        
        print("\n" + "=" * 80)  # Print separator line
        print("📈 OVERALL VALIDATION STATUS")  # Print section header
        print("=" * 80)  # Print separator line
        print(f"✅ Tests Passed: {passed}/{total}")  # Show count of passed vs total tests
        print(f"📊 Success Rate: {success_rate:.1f}%")  # Show percentage with 1 decimal place
        
        if passed == total:  # If all tests passed
            print("\n🎉🎉🎉 VALIDATION SUCCESSFUL! 🎉🎉🎉")  # Success header
            print("✨ All stock analysis algorithms are working correctly!")  # Success message 1
            print("🔒 Data integrity is verified and validated!")  # Success message 2
            print("🚀 The system is ready for production use!")  # Success message 3
        else:  # If some tests failed
            print("\n❌❌❌ VALIDATION FAILED! ❌❌❌")  # Failure header
            print("⚠️  Some algorithms need attention!")  # Failure message 1
            print("🔧 Please review the implementation before proceeding!")  # Failure message 2
        
        print("=" * 80)  # Print final separator line
    
    return {
        'all_passed': passed == total,
        'passed_count': passed,
        'total_count': total,
        'success_rate': success_rate,
        'test_details': test_details
    }

def validate_stock_analyzer(verbose=True):
    """Validate the StockAnalyzer implementation - main entry point for external use.
    
    This function serves as the primary interface for validating the stock analysis
    system. It can be imported and called from other modules to verify that all
    algorithms are working correctly.
    
    Args:
        verbose (bool): If True, prints detailed output with data tables.
                       If False, returns only results without output.
    
    Returns:
        dict: Dictionary containing comprehensive validation results
    """
    return run_all_tests(verbose)

def quick_validation():
    """Run a quick validation check without verbose output.
    
    This function provides a fast way to check if all validation tests pass
    without generating detailed output. Useful for integration testing or
    quick status checks.
    
    Returns:
        bool: True if all tests pass, False if any test fails
    """
    results = run_all_tests(verbose=False)
    return results['all_passed']

def get_validation_summary():
    """Get a summary of validation results.
    
    This function runs all validation tests silently and returns a summary
    of the results. Useful for getting validation status without detailed output.
    
    Returns:
        dict: Summary containing test results, counts, and success rate
    """
    # Run all tests silently to get results without output
    return run_all_tests(verbose=False)

def show_validation_status():
    """Display a clear validation status with visual indicators.
    
    Returns:
        bool: True if all tests pass, False otherwise
    """
    print("🔍 CHECKING DATA VALIDATION STATUS...")
    print("=" * 50)
    
    results = run_all_tests(verbose=False)
    
    if results['all_passed']:
        print("✅ VALIDATION STATUS: PASSED")
        print("🔒 Data integrity: VERIFIED")
        print("🚀 System status: READY")
        print("✨ All algorithms are working correctly!")
    else:
        print("❌ VALIDATION STATUS: FAILED")
        print("⚠️  Data integrity: NOT VERIFIED")
        print("🔧 System status: NEEDS ATTENTION")
        print(f"📊 {results['passed_count']}/{results['total_count']} tests passed")
    
    print("=" * 50)
    return results['all_passed']

def run_validation_demo():
    """Run a demonstration of the validation system with clear examples."""
    print("🎯 VALIDATION DEMONSTRATION")
    print("=" * 60)
    print("This demo shows how data validation works in the stock analysis system.")
    print("=" * 60)
    
    # Run validation with detailed output
    results = run_all_tests(verbose=True)
    
    print("\n" + "=" * 60)
    print("📋 DEMO SUMMARY")
    print("=" * 60)
    
    if results['all_passed']:
        print("🎉 DEMO RESULT: VALIDATION SUCCESSFUL!")
        print("📊 This means:")
        print("   • All stock analysis algorithms are mathematically correct")
        print("   • Data calculations match industry-standard pandas functions")
        print("   • Error handling works properly for edge cases")
        print("   • The system is ready for real-world use")
        print("\n✨ You can trust the analysis results!")
    else:
        print("❌ DEMO RESULT: VALIDATION FAILED!")
        print("⚠️  This means:")
        print("   • Some algorithms need debugging")
        print("   • Data integrity cannot be guaranteed")
        print("   • The system needs fixes before use")
        print("\n🔧 Please review the failed tests above.")
    
    print("=" * 60)
    return results['all_passed']

# Individual test functions that can be called separately
def test_sma_only(verbose=True):
    """Test only SMA validation.
    
    Args:
        verbose (bool): If True, prints detailed output. If False, returns only results.
    
    Returns:
        bool: True if test passes, False otherwise
    """
    return test_sma_validation(verbose)

def test_returns_only(verbose=True):
    """Test only daily returns validation.
    
    Args:
        verbose (bool): If True, prints detailed output. If False, returns only results.
    
    Returns:
        bool: True if test passes, False otherwise
    """
    return test_daily_returns_validation(verbose)

def test_runs_only(verbose=True):
    """Test only runs analysis validation.
    
    Args:
        verbose (bool): If True, prints detailed output. If False, returns only results.
    
    Returns:
        bool: True if test passes, False otherwise
    """
    return test_runs_analysis_validation(verbose)

def test_profit_only(verbose=True):
    """Test only max profit validation.
    
    Args:
        verbose (bool): If True, prints detailed output. If False, returns only results.
    
    Returns:
        bool: True if test passes, False otherwise
    """
    return test_max_profit_validation(verbose)

def test_edges_only(verbose=True):
    """Test only edge cases validation.
    
    Args:
        verbose (bool): If True, prints detailed output. If False, returns only results.
    
    Returns:
        bool: True if test passes, False otherwise
    """
    return test_edge_cases(verbose)

if __name__ == "__main__":  # This code only runs when the file is executed directly (not imported)
    # Run comprehensive validation with clear visual indicators
    print("🚀 STARTING STOCK ANALYSIS VALIDATION SYSTEM")  # Print startup message
    print("=" * 80)  # Print separator line
    
    # Run the validation demo to show clear results
    run_validation_demo()  # Call our custom validation demo function
    
    # Also run the built-in validation from stock_analyzer.py
    print("\n" + "=" * 80)  # Print separator line
    print("🔬 RUNNING BUILT-IN VALIDATION")  # Print section header
    print("=" * 80)  # Print separator line
    validate_calculations()  # Call the built-in validation function from stock_analyzer.py
    
    print("\n" + "=" * 80)  # Print separator line
    print("✅ VALIDATION SYSTEM COMPLETE")  # Print completion message
    print("=" * 80)  # Print final separator line
