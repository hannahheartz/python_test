"""
Main Program - Stock Analysis Tool
This is the main entry point for the stock analysis program
It provides a simple command-line interface
"""

from package.stock_functions import *  # Import all our custom functions from the package
import matplotlib.pyplot as plt  # Import matplotlib for creating charts and plots

def main():
    """
    Main function that runs the program
    """
    print("=" * 50)  # Print decorative line
    print("📈 STOCK ANALYSIS TOOL")  # Print program title
    print("=" * 50)  # Print decorative line
    print("Welcome! This tool helps you analyze stock market data.")  # Print welcome message
    print()  # Print empty line for spacing
    
    # Ask user what they want to do
    print("What would you like to do?")  # Print menu question
    print("1. Analyze a stock")  # Print option 1
    print("2. Exit")  # Print option 2
    
    # Get user choice
    choice = input("\nEnter your choice (1-2): ").strip()  # Get user input and remove whitespace
    
    if choice == "1":  # If user chose option 1
        # Stock analysis option
        analyze_stock()  # Call the stock analysis function
    elif choice == "2":  # If user chose option 2
        # Exit option
        print("Thank you for using the Stock Analysis Tool!")  # Print goodbye message
    else:  # If user entered something else
        # Invalid choice
        print("Invalid choice. Please try again.")  # Print error message
        main()  # Start over by calling main() again

def analyze_stock():
    """
    Function to analyze a stock
    """
    print("\n" + "=" * 30)  # Print separator line
    print("STOCK ANALYSIS")  # Print section header
    print("=" * 30)  # Print separator line
    
    # Get stock symbol from user
    symbol = input("Enter stock symbol (e.g., AAPL): ").strip().upper()  # Get symbol and convert to uppercase
    
    # Get time period from user
    print("\nSelect time period:")  # Print time period menu header
    print("1. 1 year")  # Print option 1
    print("2. 2 years")  # Print option 2
    print("3. 3 years")  # Print option 3
    print("4. 5 years")  # Print option 4
    print("5. Maximum available")  # Print option 5
    
    period_choice = input("Enter choice (1-5): ").strip()  # Get user's period choice
    
    # Convert choice to period string
    period_map = {  # Dictionary to map user choice to period string
        "1": "1y",  # Choice 1 maps to 1 year
        "2": "2y",  # Choice 2 maps to 2 years
        "3": "3y",  # Choice 3 maps to 3 years
        "4": "5y",  # Choice 4 maps to 5 years
        "5": "max"  # Choice 5 maps to maximum available
    }
    
    period = period_map.get(period_choice, "1y")  # Get period string, default to "1y" if invalid choice
    
    try:  # Try to execute the stock analysis, catch any errors
        print(f"\nDownloading data for {symbol}...")  # Print download message
        
        # Get stock data
        data = get_stock_data(symbol, period)  # Call function to download stock data
        
        print(f"✅ Successfully downloaded {len(data)} days of data")  # Print success message with data count
        
        # Calculate statistics
        current_price = data['Close'].iloc[-1]  # Get the most recent closing price (last row)
        price_range = f"${data['Close'].min():.2f} - ${data['Close'].max():.2f}"  # Create price range string
        
        # Calculate moving average
        sma = calculate_sma(data['Close'], 20)  # Calculate 20-day simple moving average
        current_sma = sma.iloc[-1]  # Get the most recent SMA value
        
        # Calculate daily returns
        returns = calculate_daily_returns(data['Close'])  # Calculate daily percentage returns
        
        # Calculate runs
        runs = analyze_runs(data['Close'])  # Analyze upward/downward price runs
        
        # Calculate max profit
        max_profit = calculate_max_profit(data['Close'])  # Calculate maximum possible profit
        
        # Display results
        print(f"\n📊 ANALYSIS RESULTS FOR {symbol}")  # Print results header
        print("-" * 40)  # Print separator line
        print(f"Current Price: ${current_price:.2f}")  # Print current price with 2 decimal places
        print(f"Price Range: {price_range}")  # Print price range
        print(f"20-Day Moving Average: ${current_sma:.2f}")  # Print current SMA
        print(f"Average Daily Return: {returns.mean():.4f}%")  # Print average daily return
        print(f"Volatility: {returns.std():.4f}%")  # Print volatility (standard deviation)
        print(f"Upward Days: {runs['upward_days']}")  # Print count of upward days
        print(f"Downward Days: {runs['downward_days']}")  # Print count of downward days
        print(f"Longest Upward Streak: {runs['longest_upward_streak']} days")  # Print longest upward streak
        print(f"Longest Downward Streak: {runs['longest_downward_streak']} days")  # Print longest downward streak
        print(f"Maximum Possible Profit: ${max_profit:.2f}")  # Print maximum possible profit
        
        # Ask if user wants to see a chart
        show_chart = input("\nWould you like to see a price chart? (y/n): ").strip().lower()  # Get user's chart preference
        
        if show_chart == 'y':  # If user wants to see chart
            # Create and show chart
            plt.figure(figsize=(12, 6))  # Create figure with specific size
            plt.plot(data.index, data['Close'], label=f'{symbol} Price', linewidth=2)  # Plot stock price line
            plt.plot(data.index, sma, label='20-Day Moving Average', linewidth=2, alpha=0.8)  # Plot SMA line
            plt.title(f'{symbol} Stock Price Analysis')  # Set chart title
            plt.xlabel('Date')  # Set x-axis label
            plt.ylabel('Price ($)')  # Set y-axis label
            plt.legend()  # Show legend
            plt.grid(True, alpha=0.3)  # Add grid with transparency
            plt.xticks(rotation=45)  # Rotate x-axis labels 45 degrees
            plt.tight_layout()  # Adjust layout to prevent label cutoff
            plt.show()  # Display the chart
        
    except Exception as e:  # Catch any error that occurred during analysis
        print(f"❌ Error: {str(e)}")  # Print error message with details
    
    # Ask if user wants to analyze another stock
    another = input("\nWould you like to analyze another stock? (y/n): ").strip().lower()  # Get user's choice
    if another == 'y':  # If user wants to analyze another stock
        analyze_stock()  # Call analyze_stock function again


if __name__ == "__main__":  # This code only runs when the script is executed directly (not imported)
    # This runs when the script is executed directly
    main()  # Call the main function to start the program