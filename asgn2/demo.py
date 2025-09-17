"""
Demonstration script for Stock Market Trend Analysis Project

This script showcases all the features of the stock analysis tool
with real market data and comprehensive visualizations.
"""

from stock_analyzer import StockAnalyzer, validate_calculations  # Import the main analyzer class and validation function
import matplotlib.pyplot as plt  # Import matplotlib for creating charts and plots

def demo_comprehensive_analysis():
    """
    Run a comprehensive demonstration of all features.
    """
    print("=" * 80)  # Print decorative line
    print("STOCK MARKET TREND ANALYSIS - COMPREHENSIVE DEMONSTRATION")  # Print demo title
    print("=" * 80)  # Print decorative line
    
    # Step 1: Run validation tests
    print("\n🔍 STEP 1: Running Validation Tests")  # Print step 1 header
    print("-" * 50)  # Print separator line
    validate_calculations()  # Call validation function to test all algorithms
    
    # Step 2: Analyze multiple stocks
    print("\n📊 STEP 2: Multi-Stock Analysis")  # Print step 2 header
    print("-" * 50)  # Print separator line
    
    stocks_to_analyze = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN"]  # List of popular stocks to analyze
    
    for symbol in stocks_to_analyze:  # Loop through each stock symbol
        try:  # Try to analyze each stock, catch any errors
            print(f"\nAnalyzing {symbol}...")  # Print which stock is being analyzed
            analyzer = StockAnalyzer(symbol, "1y")  # Create analyzer for 1 year of data
            
            # Quick stats
            runs = analyzer.analyze_runs()  # Analyze price runs and streaks
            max_profit, transactions = analyzer.max_profit()  # Calculate maximum possible profit
            returns = analyzer.calculate_daily_returns()  # Calculate daily returns
            
            print(f"  📈 Current Price: ${analyzer.data['Close'].iloc[-1]:.2f}")  # Print current price
            print(f"  📊 Price Range: ${analyzer.data['Close'].min():.2f} - ${analyzer.data['Close'].max():.2f}")  # Print price range
            print(f"  🔥 Longest Upward Streak: {runs['longest_upward_streak']} days")  # Print longest upward streak
            print(f"  📉 Longest Downward Streak: {runs['longest_downward_streak']} days")  # Print longest downward streak
            print(f"  💰 Max Possible Profit: ${max_profit:.2f}")  # Print maximum possible profit
            print(f"  📈 Average Daily Return: {returns.mean():.4f}%")  # Print average daily return
            print(f"  📊 Volatility (Std Dev): {returns.std():.4f}%")  # Print volatility measure
            
        except Exception as e:  # Catch any error that occurs
            print(f"  ❌ Error analyzing {symbol}: {e}")  # Print error message
    
    # Step 3: Detailed analysis of one stock
    print("\n🔬 STEP 3: Detailed Analysis - Apple Inc. (AAPL)")  # Print step 3 header
    print("-" * 50)  # Print separator line
    
    try:  # Try to perform detailed analysis, catch any errors
        analyzer = StockAnalyzer("AAPL", "2y")  # Create analyzer for Apple with 2 years of data
        analyzer.generate_report(sma_window=20)  # Generate comprehensive report with 20-day SMA
        
        # Show detailed transaction analysis
        max_profit, buy_sell_pairs = analyzer.max_profit()  # Get maximum profit and transaction pairs
        print(f"\n💼 DETAILED TRANSACTION ANALYSIS:")  # Print transaction analysis header
        print(f"Total Transactions: {len(buy_sell_pairs)}")  # Print total number of transactions
        print(f"Average Profit per Transaction: ${max_profit/len(buy_sell_pairs):.2f}" if buy_sell_pairs else "No transactions")  # Print average profit per transaction
        
        if buy_sell_pairs:  # If there are transactions to show
            print(f"\nFirst 10 Transactions:")  # Print header for transaction table
            print("-" * 80)  # Print separator line
            print(f"{'#':<3} {'Buy Date':<12} {'Buy Price':<10} {'Sell Date':<12} {'Sell Price':<10} {'Profit':<10}")  # Print table header
            print("-" * 80)  # Print separator line
            
            for i, (buy_idx, sell_idx) in enumerate(buy_sell_pairs[:10], 1):  # Loop through first 10 transactions
                buy_date = analyzer.data.index[buy_idx].strftime('%Y-%m-%d')  # Format buy date
                sell_date = analyzer.data.index[sell_idx].strftime('%Y-%m-%d')  # Format sell date
                buy_price = analyzer.data['Close'].iloc[buy_idx]  # Get buy price
                sell_price = analyzer.data['Close'].iloc[sell_idx]  # Get sell price
                profit = sell_price - buy_price  # Calculate profit for this transaction
                
                print(f"{i:<3} {buy_date:<12} ${buy_price:<9.2f} {sell_date:<12} ${sell_price:<9.2f} ${profit:<9.2f}")  # Print transaction details
        
    except Exception as e:  # Catch any error that occurs
        print(f"Error in detailed analysis: {e}")  # Print error message
    
    # Step 4: Algorithm explanation
    print("\n🧮 STEP 4: Algorithm Explanations")  # Print step 4 header
    print("-" * 50)  # Print separator line
    
    print("""  # Print multi-line explanation of algorithms
    📊 SIMPLE MOVING AVERAGE (SMA):  # Explain SMA algorithm
    - Calculates the average price over a specified window  # Explain what SMA does
    - Smooths out short-term price fluctuations  # Explain purpose
    - Formula: SMA(n) = (P1 + P2 + ... + Pn) / n  # Show mathematical formula
    
    📈 RUNS ANALYSIS:  # Explain runs analysis
    - Identifies consecutive days of price increases/decreases  # Explain what it does
    - Tracks longest streaks in each direction  # Explain what it tracks
    - Helps identify market momentum and trends  # Explain purpose
    
    💰 MAXIMUM PROFIT ALGORITHM:  # Explain max profit algorithm
    - Implements "Best Time to Buy and Sell Stock II" solution  # Explain algorithm type
    - Allows multiple transactions for maximum profit  # Explain capability
    - Strategy: Buy when price will rise, sell when price will fall  # Explain strategy
    - Optimizes for total profit across all transactions  # Explain optimization goal
    
    📊 DAILY RETURNS:  # Explain daily returns calculation
    - Calculates percentage change from day to day  # Explain what it calculates
    - Formula: Return = (Price_today - Price_yesterday) / Price_yesterday * 100  # Show formula
    - Measures daily volatility and performance  # Explain purpose
    """)  # End of multi-line explanation
    
    print("\n🎯 STEP 5: Key Insights")  # Print step 5 header
    print("-" * 50)  # Print separator line
    
    try:  # Try to generate insights, catch any errors
        # Analyze a few stocks for insights
        insights = []  # Initialize list to store insights
        for symbol in ["AAPL", "GOOGL", "MSFT"]:  # Loop through selected stocks
            try:  # Try to analyze each stock
                analyzer = StockAnalyzer(symbol, "1y")  # Create analyzer for 1 year of data
                runs = analyzer.analyze_runs()  # Analyze price runs
                max_profit, _ = analyzer.max_profit()  # Calculate maximum profit
                returns = analyzer.calculate_daily_returns()  # Calculate daily returns
                
                insights.append({  # Add insights for this stock to the list
                    'symbol': symbol,  # Stock symbol
                    'volatility': returns.std(),  # Volatility measure
                    'max_profit': max_profit,  # Maximum possible profit
                    'longest_up': runs['longest_upward_streak'],  # Longest upward streak
                    'longest_down': runs['longest_downward_streak']  # Longest downward streak
                })
            except:  # If error occurs analyzing this stock
                continue  # Skip to next stock
        
        if insights:  # If we have insights to display
            print("📊 VOLATILITY COMPARISON:")  # Print volatility comparison header
            for insight in sorted(insights, key=lambda x: x['volatility'], reverse=True):  # Sort by volatility (highest first)
                print(f"  {insight['symbol']}: {insight['volatility']:.2f}% daily volatility")  # Print volatility for each stock
            
            print("\n💰 PROFIT POTENTIAL:")  # Print profit potential header
            for insight in sorted(insights, key=lambda x: x['max_profit'], reverse=True):  # Sort by max profit (highest first)
                print(f"  {insight['symbol']}: ${insight['max_profit']:.2f} max possible profit")  # Print max profit for each stock
            
            print("\n🔥 TREND STRENGTH:")  # Print trend strength header
            for insight in insights:  # Loop through all insights
                print(f"  {insight['symbol']}: {insight['longest_up']} day up streak, {insight['longest_down']} day down streak")  # Print streak information
    
    except Exception as e:  # Catch any error that occurs
        print(f"Error generating insights: {e}")  # Print error message
    
    print("\n" + "=" * 80)  # Print separator line
    print("🎉 DEMONSTRATION COMPLETE!")  # Print completion message
    print("=" * 80)  # Print separator line
    print("""  # Print multi-line summary of project features
    This project demonstrates:  # Start of feature list
    ✅ Real-time stock data fetching with yfinance  # Feature 1
    ✅ Technical analysis calculations (SMA, runs, returns)  # Feature 2
    ✅ Advanced algorithm implementation (max profit optimization)  # Feature 3
    ✅ Comprehensive data visualization  # Feature 4
    ✅ Robust validation and testing  # Feature 5
    ✅ Professional code structure and documentation  # Feature 6
    
    The tool is ready for educational use and can be extended  # Educational note
    with additional technical indicators and analysis methods.  # Extension note
    """)  # End of multi-line summary

if __name__ == "__main__":  # This code only runs when the script is executed directly (not imported)
    # Set matplotlib style for better plots
    plt.style.use('seaborn-v0_8')  # Set matplotlib style for better looking plots
    
    # Run comprehensive demonstration
    demo_comprehensive_analysis()  # Call the main demonstration function
