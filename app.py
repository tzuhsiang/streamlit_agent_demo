import streamlit as st
import asyncio
import pandas as pd
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Streamlit Page Config
st.set_page_config(page_title="Yahoo Finance MCP Agent", page_icon="📈", layout="wide")

st.title("📈 互動式台股查詢 Agent (MCP Powered)")
st.caption("透過 MCP 協議調用 Yahoo Finance API 查詢股價")

# Layout: Left for Input, Right for Output
col1, col2 = st.columns([1, 2])

with col1:
    st.header("查詢設定")
    ticker_input = st.text_input("輸入台股代號 (例如 2330)", value="2330")
    days_input = st.slider("查詢天數", min_value=5, max_value=90, value=30)
    
    search_btn = st.button("查詢股價", type="primary")

async def run_mcp_client(ticker, days):
    # Connect to our local MCP server
    server_params = StdioServerParameters(
        command="python",
        args=["tools/yahoo_server.py"],
        env=None
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # Call the tool provided by the server
            result = await session.call_tool("get_stock_history", arguments={"ticker": ticker, "days": days})
            
            return result.content[0].text

with col2:
    st.header("查詢結果")
    
    if search_btn:
        status_container = st.status("Agent 運作中...", expanded=True)
        status_container.write("正在連接 MCP Server (YahooStockService)...")
        
        try:
            # Run the async MCP client
            status_container.write(f"正在調用工具: get_stock_history({ticker_input}, {days_input})...")
            
            # Since streamlit is sync, we use asyncio.run to call our async function
            json_data = asyncio.run(run_mcp_client(ticker_input, days_input))
            
            status_container.write("收到數據，正在解析...")
            
            # Check for error string
            if json_data.startswith("Error"):
                status_container.update(label="查詢失敗", state="error")
                st.error(json_data)
            else:
                # Parse JSON to DataFrame
                data = json.loads(json_data)
                df = pd.DataFrame(data)
                
                # Convert Date back to datetime for proper plotting
                df['Date'] = pd.to_datetime(df['Date'])
                df.set_index('Date', inplace=True)
                
                status_container.update(label="查詢完成", state="complete", expanded=False)
                
                # Validation and Display
                if not df.empty:
                    st.subheader(f"{ticker_input} 近 {days_input} 天股價走勢")
                    st.line_chart(df['Close'])
                    
                    with st.expander("查看詳細數據"):
                        st.dataframe(df)
                else:
                    st.warning("查無數據。")
                    
        except Exception as e:
            status_container.update(label="發生系統錯誤", state="error")
            st.error(f"System Error: {str(e)}")

    else:
        st.info("請在左側輸入代號並點擊查詢。")
