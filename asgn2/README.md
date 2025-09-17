# 📈 Stock Analysis Tool - Simple Web App

A beginner-friendly stock market analysis tool with a web interface built using Streamlit. This tool helps you analyze stock trends, calculate moving averages, and process files.

## 🚀 Quick Start Guide

### Step 1: Install Prerequisites

**Option A: Using pip (Recommended)**
```bash
pip install -r requirements.txt
```

**Option B: Install packages individually**
```bash
pip install streamlit yfinance pandas numpy matplotlib plotly
```

### Step 2: Launch the Web App

**Option A: Easy Way (Double-click to start)**
1. Navigate to the `stock_analysis_project` folder
2. Double-click `start_webapp.bat`
3. Your web browser will open automatically

**Option B: Command Line Way**
1. Open Command Prompt or PowerShell
2. Navigate to the project folder: `cd stock_analysis_project`
3. Run: `streamlit run webapp.py`

**What happens next:**
1. Your web browser will automatically open
2. You'll see the Stock Analysis Tool interface
3. The app will be running at `http://localhost:8501`
4. If it doesn't open automatically, go to `http://localhost:8501` in your browser

### Step 3: Using the Web App

#### 📊 Stock Analysis Page (Main Page)

1. **Select Stock**: Choose from dropdown of popular stocks (AAPL, GOOGL, MSFT, etc.)
2. **Or Enter Custom Symbol**: Type any stock symbol in the custom field
3. **Select Time Period**: Choose from dropdown (1y, 2y, 3y, 5y, max)
4. **Set Moving Average Window**: Use slider to choose period (5-100 days)
5. **Click "🔍 Analyze Stock" Button**: This is the main button to start analysis
6. **View Results**: Use the tabs to see different analysis:
   - **📈 Price Chart**: Shows stock price and moving average with **INTERACTIVE** slider
   - **📊 Statistics**: Basic stock information and metrics
   - **📉 Returns**: Daily percentage changes and volatility
   - **💰 Profit Analysis**: Maximum profit and trend streaks

**🔄 Interactive Moving Average**: After analyzing a stock, you can slide the moving average window in the Price Chart tab to see the chart update in real-time!

#### ❓ Help Page

1. **Click "Help" in the sidebar**
2. **Read Instructions**: Detailed guide on how to use each feature
3. **Common Stock Symbols**: List of popular stock symbols to try

## 🗂️ Project Structure

```
stock_analysis_project/
├── package/                 # Main package folder
│   ├── __init__.py         # Makes package importable
│   └── stock_functions.py  # All analysis functions
├── webapp.py               # Streamlit web application
├── main.py                 # Command-line version
├── start_webapp.bat        # Easy startup for web app (double-click)
├── start_commandline.bat   # Easy startup for command line (double-click)
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🔧 How to Use Each File

### 1. `webapp.py` - Web Application
- **Purpose**: Main web interface using Streamlit
- **How to run**: `streamlit run webapp.py`
- **Features**: Interactive web interface with buttons and charts

### 2. `main.py` - Command Line Version
- **Purpose**: Text-based interface for terminal/command prompt
- **How to run**: `python main.py` or double-click `start_commandline.bat`
- **Features**: Simple text menus and basic charts
- **Menu Options**: 1. Analyze a stock, 2. Exit

### 3. `package/stock_functions.py` - Core Functions
- **Purpose**: Contains all the analysis functions
- **Functions included**:
  - `get_stock_data()`: Downloads stock data from Yahoo Finance
  - `calculate_sma()`: Calculates Simple Moving Average
  - `calculate_daily_returns()`: Calculates daily percentage returns
  - `analyze_runs()`: Finds upward/downward price streaks
  - `calculate_max_profit()`: Calculates maximum possible profit

### 4. `test_validation.py` - Quality Assurance & Validation Tool
- **Purpose**: Comprehensive testing and validation of stock analysis algorithms
- **How to use**: 
  - **Standalone**: `python test_validation.py` (runs all tests with detailed output)
  - **As module**: Import functions for integration testing
- **Features**:
  - Validates calculations against pandas reference implementations
  - Tests edge cases and error handling
  - Can be used both as standalone tool and callable module
  - Supports both verbose and silent modes for integration

### 5. `start_webapp.bat` - Easy Web App Launcher
- **Purpose**: One-click startup for the web application
- **How to use**: Double-click this file to start the web app
- **What it does**: Runs `streamlit run webapp.py` automatically

### 6. `start_commandline.bat` - Easy Command Line Launcher
- **Purpose**: One-click startup for the command-line version
- **How to use**: Double-click this file to start the command-line tool
- **What it does**: Runs `python main.py` automatically

## 📋 Detailed Instructions

### For Stock Analysis:

1. **Open the web app** by running `streamlit run webapp.py`
2. **Navigate to "Stock Analysis"** (should be selected by default)
3. **Select a stock** from the dropdown (AAPL, GOOGL, MSFT, etc.)
4. **Or enter a custom symbol** in the text field below
5. **Select time period** from the dropdown menu
6. **Set moving average window** using the slider (5-100 days)
7. **Click the "🔍 Analyze Stock" button** - this is the main action button
8. **Wait for data download** - you'll see a loading spinner
9. **Explore the results** using the four tabs:
   - **Price Chart**: Shows stock price over time with moving average and current settings
   - **Statistics**: Displays current price, price range, and basic info
   - **Returns**: Shows daily percentage changes and volatility
   - **Profit Analysis**: Shows maximum profit and trend analysis

## 🎯 Key Buttons and Their Functions

### Main Buttons:
- **🔍 Analyze Stock**: Downloads data and performs analysis

### Navigation:
- **Stock Analysis**: Main analysis page (default)
- **Help**: Instructions and help page

### Controls:
- **Stock Dropdown**: Select from popular stocks
- **Custom Symbol Input**: Enter any stock symbol
- **Time Period Dropdown**: Choose data range
- **Moving Average Slider**: Set window size (5-100 days)

### Interactive Features:
- **🔄 Real-time Moving Average**: Slide to change window size and see chart update instantly
- **📊 Live Statistics**: Moving average stats update as you slide
- **🎯 Session Memory**: Data stays loaded until you analyze a new stock
- **⚡ Instant Updates**: No need to click buttons for moving average changes

## 🐛 Troubleshooting

### Common Issues:

1. **"Module not found" error**:
   - Run: `pip install -r requirements.txt`

2. **"No data found" error**:
   - Check if the stock symbol is correct
   - Try a different stock symbol like AAPL, GOOGL, MSFT

3. **Web app won't start**:
   - Make sure you're in the correct directory
   - Run: `streamlit run webapp.py`

4. **File upload issues**:
   - Make sure the file isn't too large
   - Try with a smaller file first

## 📚 Understanding the Results

### Stock Analysis Results:

- **Current Price**: Latest stock price
- **Price Range**: Lowest to highest price in the period
- **Moving Average**: Smoothed price trend (reduces noise)
- **Daily Returns**: How much price changed each day (%)
- **Volatility**: How much price fluctuates (higher = more risky)
- **Maximum Profit**: Best possible profit with optimal buying/selling
- **Runs**: Consecutive days of price increases or decreases

### File Processing:

- **Automatic Renaming**: Files get `.txt` extension added
- **Text Conversion**: Any file type is converted to readable text
- **Download Option**: Processed files can be downloaded

## 🎓 Educational Value

This project teaches:
- **Data Analysis**: Working with stock market data
- **Web Development**: Creating interactive web apps with Streamlit
- **File Processing**: Handling different file types
- **Financial Concepts**: Moving averages, returns, volatility
- **Python Programming**: Functions, error handling, data visualization

## 🧪 Using the Validation Tool

The `test_validation.py` file serves dual purposes:

### As a Standalone Quality Assurance Tool:
```bash
python test_validation.py
```
This runs comprehensive validation tests with detailed output.

### As a Callable Module for Integration:
```python
from test_validation import (
    validate_stock_analyzer,
    quick_validation,
    test_sma_only,
    test_returns_only
)

# Quick validation (silent)
if quick_validation():
    print("All tests passed!")

# Full validation with results
results = validate_stock_analyzer(verbose=False)
print(f"Success rate: {results['success_rate']:.1f}%")

# Test specific functionality
sma_ok = test_sma_only(verbose=False)
returns_ok = test_returns_only(verbose=False)
```

### Available Functions:
- `validate_stock_analyzer(verbose=True)`: Run all tests, returns detailed results
- `quick_validation()`: Quick boolean check if all tests pass
- `test_sma_only(verbose=True)`: Test only Simple Moving Average
- `test_returns_only(verbose=True)`: Test only daily returns calculation
- `test_runs_only(verbose=True)`: Test only runs analysis
- `test_profit_only(verbose=True)`: Test only max profit calculation
- `test_edges_only(verbose=True)`: Test only edge cases

## 🔧 Customization

You can easily modify the code to:
- Add more stock analysis features
- Change the web interface design
- Add more file processing options
- Include additional charts and visualizations
- Add custom validation tests

## 📞 Support

If you encounter any issues:
1. Check the Help page in the web app
2. Review the error messages carefully
3. Make sure all dependencies are installed
4. Try with different stock symbols or files

---

**Happy Analyzing! 📈📊**