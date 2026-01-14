from mcp.server.fastmcp import FastMCP
import yfinance as yf
import pandas as pd

# Create an MCP server
mcp = FastMCP("YahooStockService")

@mcp.tool()
def get_stock_history(ticker: str, days: int = 30) -> str:
    """
    Get historical stock data from Yahoo Finance.
    
    Args:
        ticker: The stock symbol. If all digits (e.g., '2330'), '.TW' will be appended automatically.
        days: Number of days of history to retrieve.
    
    Returns:
        JSON string containing the stock history data (Date, Open, High, Low, Close, Volume).
    """
    # Auto-append .TW for Taiwan stocks if user only inputs numbers
    original_ticker = ticker
    if ticker.isdigit():
        ticker = f"{ticker}.TW"
    
    print(f"Fetching data for {ticker} over {days} days...")
    
    try:
        stock = yf.Ticker(ticker)
        # Fetch history
        hist = stock.history(period=f"{days}d")
        
        if hist.empty:
            return f"Error: No data found for ticker '{original_ticker}' (tried '{ticker}')."
        
        # Reset index to make 'Date' a column
        hist = hist.reset_index()
        
        # Format Date to string to ensure JSON serialization compatibility
        hist['Date'] = hist['Date'].dt.strftime('%Y-%m-%d')
        
        # Return as JSON string
        return hist.to_json(orient="records")
        
    except Exception as e:
        return f"Error: Failed to fetch data. {str(e)}"

if __name__ == "__main__":
    mcp.run()
