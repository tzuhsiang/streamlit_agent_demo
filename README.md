# 📈 Streamlit Agent Demo (MCP Powered)

這是一個示範如何將 **Streamlit** 前端應用程式與 **Model Context Protocol (MCP)** 整合的專案。
本專案實作了一個互動式的股票查詢 Agent，使用者可以透過 Streamlit 介面輸入股票代號，背後則透過 MCP 協議與一個專門負責抓取 Yahoo Finance 數據的 Python Tool Server 進行通訊。

## ✨ 功能特色

- **MCP 架構實踐**：展示如何使用 `mcp` Python SDK 建立 Client (Streamlit) 與 Server (Yahoo Tools) 的連線。
- **即時股價查詢**：整合 `yfinance` 套件，獲取真實市場數據。
- **台股友善設計**：輸入純數字代號（如 `2330`）時，系統會自動轉換為 Yahoo Finance 的台股格式（`2330.TW`）。
- **互動式視覺化**：使用 Streamlit 內建圖表展示股價走勢，並提供詳細數據表格查看。
- **容器化支援**：提供 Docker 與 Docker Compose 配置，一鍵啟動完整環境。

## 🏗️ 系統架構

本專案採用 **Client-Server** 架構，透過標準輸入/輸出 (Stdio) 進行 MCP 通訊：

```mermaid
graph LR
    User[使用者] -->|操作介面| Streamlit["Streamlit App\n(MCP Client)"]
    Streamlit <-->|Stdio 通訊| MCPServer["Yahoo Tool Server\n(MCP Server)"]
    MCPServer <-->|API 請求| YFinance[Yahoo Finance API]
    
    subgraph "Frontend Layer"
        Streamlit
    end
    
    subgraph "Backend Tool Layer"
        MCPServer
    end
```

### 核心組件
1.  **前端 (`app.py`)**：
    -   負責 UI 呈現與使用者互動。
    -   內建 MCP Client，透過 `stdio_client` 啟動並連接後端工具伺服器。
    -   接收用戶輸入 (股票代號、天數)，發送請求給 Server。
2.  **後端工具 (`tools/yahoo_server.py`)**：
    -   使用 `FastMCP` 建立的輕量級伺服器。
    -   提供 `get_stock_history` 工具函數。
    -   處理 `yfinance` 數據抓取與格式化。

## 🚀 快速開始

### 方法一：使用 Docker (推薦)

如果您已安裝 Docker 與 Docker Compose，這是最簡單的啟動方式：

1.  **Clone 專案**
    ```bash
    git clone https://github.com/tzuhsiang/streamlit_agent_demo.git
    cd streamlit_agent_demo
    ```

2.  **啟動服務**
    ```bash
    docker-compose up --build
    ```

3.  **訪問應用**
    打開瀏覽器前往 [http://localhost:8501](http://localhost:8501)

### 方法二：本地開發環境

1.  **環境準備**
    確保您已安裝 Python 3.10+ (MCP 協議需要較新的 Python 版本)。

2.  **安裝依賴**
    建議建立虛擬環境：
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # macOS/Linux
    # .venv\Scripts\activate   # Windows
    ```
    
    安裝套件：
    ```bash
    pip install -r requirements.txt
    ```

3.  **執行應用程式**
    ```bash
    streamlit run app.py
    ```

## 📂 專案結構

```
streamlit_agent_demo/
├── app.py                  # Streamlit 主程式 (MCP Client)
├── tools/
│   └── yahoo_server.py     # Yahoo Finance 工具服務 (MCP Server)
├── requirements.txt        # Python 依賴清單
├── Dockerfile              # Docker 建置檔
├── docker-compose.yml      # Docker Compose 配置
└── README.md               # 專案說明文件
```

## 🛠️ 技術棧

-   **Frontend**: [Streamlit](https://streamlit.io/)
-   **Agent Protocol**: [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)
-   **Data Source**: [yfinance](https://pypi.org/project/yfinance/)
-   **Runtime**: Python 3.9+
