from smolagents import Tool, tool, LiteLLMModel, CodeAgent, DuckDuckGoSearchTool
from dotenv import load_dotenv
import yfinance as yf

load_dotenv()

model = LiteLLMModel(
        model_id="groq/llama-3.3-70b-versatile",
        temperature=0.2,
)

@tool
def get_crypto_price(symbol: str) -> str:
    """
    Gets the current price of the crypto symbol given. symbol can be given as common name first change that to actual ticker symbol for example user gives bitcoing convert it to BTC-USD which is the actual symbol.
    Args:
        symbol: The ticker symbol of the crypto example BTC-USD.
    """

    ticker = yf.Ticker(symbol)
    price = ticker.fast_info['last_price']
    return f"the current price of the {symbol} is {price:.2f}"

class StockAnalysisTool(Tool):
    name = "stock_analyser"
    description = "returns key matrics for any stock including current price"

    inputs = {
        "symbol": {
            "type":"string",
            "description": "Stock ticker example AAPL, TSLA, RELIANCE.NS"
        }
    }
    output_type = "string"

    def forward(self, symbol: str):
        ticker = yf.Ticker(symbol)
        info = ticker.info
        price = info.get('currentPrice', 'N/A')
        pe = info.get('trailingPE', 'N/A')
        cap = info.get('marketCap', 0)
        high = info.get('fiftyTwoWeekHigh', 'N/A')
        low = info.get('fiftyTwoWeekLow', 'N/A')
        
        return f"Stock: {symbol} | Price: ${price} | PE: {pe} | MarketCap: ${cap:,} | 52W: ${low} - ${high}"

agent = CodeAgent(
    model = model,
    tools = [DuckDuckGoSearchTool(), get_crypto_price, StockAnalysisTool()]
)
agent.run("""
Do exactly these 3 things:
1. Get the current price of Bitcoin (BTC-USD)
2. Analyse AAPL stock and give me its key metrics
3. Search for latest news about Tesla stock

Then give me a combined summary of all 3 results.
""")