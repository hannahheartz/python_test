"""
Stock Analysis Web App
This is a simple web application using Streamlit for stock market analysis
"""

import streamlit as st  # For creating the web interface
import pandas as pd     # For working with data
import matplotlib.pyplot as plt  # For creating charts
import plotly.express as px  # For interactive charts
from package.stock_functions import *  # Import all our custom functions

# Set the page title and icon
st.set_page_config(
    page_title="Stock Analysis Tool",
    page_icon="📈",
    layout="wide"
)

# Create the main title
st.title("📈 Stock Market Analysis Tool")
st.write("Simple tool to analyze stock market trends and patterns")

# Create a sidebar for navigation
st.sidebar.title("Navigation")
page = st.sidebar.selectbox("Choose a page:", ["Stock Analysis", "Help"])

if page == "Stock Analysis":
    # Main stock analysis page
    st.header("📊 Analyze Stock Data")
    
    # Create three columns for input
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Dropdown for popular stocks
        stock_options = {
            "AAPL": "Apple Inc.",
            "GOOGL": "Google (Alphabet)",
            "MSFT": "Microsoft",
            "TSLA": "Tesla",
            "AMZN": "Amazon",
            "META": "Meta (Facebook)",
            "NFLX": "Netflix",
            "NVDA": "NVIDIA",
            "JPM": "JPMorgan Chase",
            "JNJ": "Johnson & Johnson",
            "V": "Visa",
            "PG": "Procter & Gamble"
        }
        
        selected_stock = st.selectbox(
            "Select Stock:",
            options=list(stock_options.keys()),
            format_func=lambda x: f"{x} - {stock_options[x]}",
            help="Choose from popular stocks"
        )
        
        # Also allow custom input
        custom_symbol = st.text_input(
            "Or enter custom symbol:",
            placeholder="Enter any stock symbol",
            help="Enter any valid stock symbol"
        )
        
        # Use custom symbol if provided, otherwise use selected stock
        symbol = custom_symbol.upper() if custom_symbol else selected_stock
    
    with col2:
        # Dropdown for time period
        period = st.selectbox(
            "Select Time Period:",
            ["1y", "2y", "3y", "5y", "max"],
            help="Choose how much historical data to download"
        )
    
    with col3:
        # Moving average window selector
        sma_window = st.slider(
            "Moving Average Window:",
            min_value=5,
            max_value=100,
            value=20,
            step=5,
            help="Number of days for moving average calculation"
        )
    
    # Button to analyze the stock
    analyze_button = st.button("🔍 Analyze Stock", type="primary")
    
    if analyze_button:
        try:
            # Show a loading spinner
            with st.spinner("Downloading stock data..."):
                # Get the stock data using our function
                data = get_stock_data(symbol.upper(), period)
            
            # Display success message
            st.success(f"Successfully downloaded {len(data)} days of data for {symbol.upper()}")
            
            # Store data in session state for interactive updates
            st.session_state['stock_data'] = data
            st.session_state['stock_symbol'] = symbol.upper()
            st.session_state['time_period'] = period
            
        except Exception as e:
            # Show error message if something goes wrong
            st.error(f"Error analyzing stock: {str(e)}")
    
    # Check if we have data to display
    if 'stock_data' in st.session_state:
        data = st.session_state['stock_data']
        symbol = st.session_state['stock_symbol']
        period = st.session_state['time_period']
        
        # Create tabs for different analysis
        tab1, tab2, tab3, tab4 = st.tabs(["📈 Price Chart", "📊 Statistics", "📉 Returns", "💰 Profit Analysis"])
        
        with tab1:
            # Price chart tab
            st.subheader("Stock Price Chart")
            
            # Display current settings
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Stock Symbol", symbol)
            with col2:
                st.metric("Time Period", period)
            with col3:
                st.metric("Moving Average Window", f"{sma_window} days")
            
            # Interactive moving average slider
            st.write("**Adjust Moving Average Window:**")
            interactive_sma_window = st.slider(
                "Moving Average Days:",
                min_value=5,
                max_value=min(100, len(data)),
                value=sma_window,
                step=1,
                key="interactive_sma",
                help="Slide to change the moving average window in real-time"
            )
            
            # Calculate moving average using the interactive window
            sma = calculate_sma(data['Close'], interactive_sma_window)
            
            # Create the chart
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.plot(data.index, data['Close'], label=f'{symbol} Price', linewidth=2, color='blue')
            ax.plot(data.index, sma, label=f'SMA({interactive_sma_window})', linewidth=2, alpha=0.8, color='red')
            ax.set_title(f'{symbol} Stock Price and Moving Average ({interactive_sma_window} days)')
            ax.set_xlabel('Date')
            ax.set_ylabel('Price ($)')
            ax.legend()
            ax.grid(True, alpha=0.3)
            
            # Display the chart
            st.pyplot(fig)
            
            # Show some statistics about the moving average
            st.write("**Moving Average Statistics:**")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Current SMA", f"${sma.iloc[-1]:.2f}")
            with col2:
                st.metric("SMA Min", f"${sma.min():.2f}")
            with col3:
                st.metric("SMA Max", f"${sma.max():.2f}")
            
        with tab2:
            # Statistics tab
            st.subheader("Stock Statistics")
            
            # Calculate basic statistics
            current_price = data['Close'].iloc[-1]
            price_range = f"${data['Close'].min():.2f} - ${data['Close'].max():.2f}"
            
            # Display statistics in columns
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Current Price", f"${current_price:.2f}")
                st.metric("Price Range", price_range)
            
            with col2:
                st.metric("Total Days", len(data))
                st.metric("Start Date", data.index[0].strftime('%Y-%m-%d'))
            
            with col3:
                st.metric("End Date", data.index[-1].strftime('%Y-%m-%d'))
                st.metric("Average Volume", f"{data['Volume'].mean():,.0f}")
        
        with tab3:
            # Returns analysis tab
            st.subheader("Daily Returns Analysis")
            
            # Calculate daily returns
            returns = calculate_daily_returns(data['Close'])
            
            # Display returns statistics
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Average Daily Return", f"{returns.mean():.4f}%")
                st.metric("Best Day", f"{returns.max():.4f}%")
            
            with col2:
                st.metric("Worst Day", f"{returns.min():.4f}%")
                st.metric("Volatility (Std Dev)", f"{returns.std():.4f}%")
            
            # Create returns chart
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.plot(data.index, returns, color='purple', linewidth=1)
            ax.set_title(f'{symbol} Daily Returns')
            ax.set_xlabel('Date')
            ax.set_ylabel('Daily Returns (%)')
            ax.grid(True, alpha=0.3)
            ax.axhline(y=0, color='red', linestyle='--', alpha=0.5)
            
            # Display the returns chart
            st.pyplot(fig)
        
        with tab4:
            # Profit analysis tab
            st.subheader("Maximum Profit Analysis")
            
            # Calculate maximum profit
            max_profit = calculate_max_profit(data['Close'])
            
            # Display profit information
            st.metric("Maximum Possible Profit", f"${max_profit:.2f}")
            
            # Calculate runs analysis
            runs = analyze_runs(data['Close'])
            
            # Display runs statistics
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Upward Days", runs['upward_days'])
                st.metric("Longest Upward Streak", f"{runs['longest_upward_streak']} days")
            
            with col2:
                st.metric("Downward Days", runs['downward_days'])
                st.metric("Longest Downward Streak", f"{runs['longest_downward_streak']} days")
    

elif page == "Help":
    # Help page
    st.header("❓ Help and Instructions")
    
    st.subheader("How to Use This Tool:")
    
    st.write("""
    **How to Use This Tool:**
    
    **1. Select a Stock:**
    - Choose from the dropdown of popular stocks (AAPL, GOOGL, MSFT, etc.)
    - Or enter any custom stock symbol in the text field
    
    **2. Choose Time Period:**
    - Select how much historical data you want (1 year, 2 years, etc.)
    
    **3. Set Moving Average Window:**
    - Use the slider to choose the moving average period (5-100 days)
    - This affects how smooth the trend line appears
    
    **4. Analyze:**
    - Click the "🔍 Analyze Stock" button
    - View results in different tabs:
        - Price Chart: Shows stock price and moving average
        - Statistics: Basic stock information
        - Returns: Daily percentage changes
        - Profit Analysis: Maximum profit and trend analysis
    
    **Understanding the Results:**
    - **Moving Average**: Smoothed price trend over time
    - **Daily Returns**: How much the price changed each day
    - **Volatility**: How much the price fluctuates (higher = more risky)
    - **Maximum Profit**: Best possible profit if you bought/sold optimally
    - **Runs**: Consecutive days of price increases or decreases
    """)
    
    st.subheader("Common Stock Symbols:")
    st.write("""
    - AAPL: Apple Inc.
    - GOOGL: Google (Alphabet)
    - MSFT: Microsoft
    - TSLA: Tesla
    - AMZN: Amazon
    - META: Meta (Facebook)
    - NFLX: Netflix
    - NVDA: NVIDIA
    """)

# Footer
st.markdown("---")
st.markdown("Made with ❤️ using Streamlit")
