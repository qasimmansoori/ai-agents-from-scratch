# AI Agents From Scratch

Building production-grade AI agents using smolagents, LangChain, Google ADK, and MCP — documented as I learn.

## What This Repo Is

This is my hands-on learning journal for agentic AI development. Every folder is a working agent I built while going through the HuggingFace AI Agents Course and beyond. No tutorial clones — each one uses real financial data from live APIs.

## Agents Built So Far

### Financial Agent (`stock_agent.py`)
A multi-tool financial analysis agent that combines 3 different tool types in one run.

**What it does:**
- Fetches real-time cryptocurrency prices via yfinance
- Analyses any stock with full fundamentals (PE ratio, market cap, 52W range)
- Searches live news for any company

**Tools used:**
- `@tool` decorator — crypto price fetcher
- Class-based `Tool` — stock analyser with full metrics
- `DuckDuckGoSearchTool` — live news search

**Sample output:**
```
Bitcoin price: $71,296.92
AAPL: Price $251.62 | PE 31.81 | MarketCap $3.69T | 52W $169.21 - $288.62
Tesla: Terafab Project launching, $4.3B battery plant with LG confirmed
```

## Tech Stack

- **Agent Framework:** smolagents
- **LLM:** Groq (llama-3.3-70b-versatile) — free and fast
- **Financial Data:** yfinance
- **Search:** DuckDuckGo
- **Language:** Python 3.11+

## Setup

```bash
# Clone the repo
git clone https://github.com/qasimmansoori/ai-agents-from-scratch.git
cd ai-agents-from-scratch

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Add your API keys to .env
```

## Environment Variables

Create a `.env` file with:
```
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key
```

Get free API keys:
- Groq: console.groq.com
- Gemini: aistudio.google.com

## Run

```bash
python stock_agent.py
```

## What's Coming Next

- [ ] Multi-agent pipeline — agents passing data to each other
- [ ] RAG agent — chat with finance books using ChromaDB
- [ ] Google ADK multi-agent system
- [ ] MCP server for financial data
- [ ] Full AlphaAgent — AI financial analyst system

## Learning Path

This repo follows my 30-day roadmap to becoming an AI engineer:

| Week | Focus | Status |
|------|-------|--------|
| Week 1 | HuggingFace Agents Course + Claude SDK + MCP | 🔄 In Progress |
| Week 2 | Google ADK + Multi-agent systems | ⏳ Upcoming |
| Week 3 | LangChain + RAG + ChromaDB | ⏳ Upcoming |
| Week 4 | Full pipeline + Company Intelligence Agent | ⏳ Upcoming |

## Connect

Building in public. Follow the journey on LinkedIn.

---
*Built with real market data. Not financial advice.*
