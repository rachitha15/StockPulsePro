# replit.md

## Overview

This is a fully functional REST API service built with FastAPI that provides comprehensive Indian stock market metrics and analytics. The application serves three main endpoints for stock data analysis, focuses on tracking a predefined watchlist of 70 NSE (National Stock Exchange) stocks across key growth sectors, fetches historical data from Yahoo Finance, and performs advanced technical analysis calculations. All metrics are based on **previous trading day closing data** for consistency. It's production-ready and designed to serve as a backend service for Custom GPTs and stock market monitoring applications.

## Recent Changes (September 30, 2025)

- ✅ **Sector Benchmarks & Grouped Response**: Added 4 sector benchmark indices (HEALTHIETF.NS, ^CNXIT, AXISCETF.NS, FINIETF.NS) and restructured /watchlist/metrics to return grouped data by category with benchmark metrics for easy sector comparison
- ✅ **Peak Date Metric**: Added peak_7d_date field showing the exact date when 7-day high occurred for better timing analysis
- ✅ **Previous Day Close Metrics**: Modified all endpoints to return previous trading day closing data instead of real-time metrics for consistency
- ✅ **Comprehensive Watchlist**: Expanded from 10 to 70 NSE stocks across Platform/Fintech (18), Healthcare (15), IT (8), Consumption (15), and Financial Services (14) sectors
- ✅ **Ticker Symbol Updates**: Corrected failing tickers (ETERNAL for Zomato, POLICYBZR for PB Fintech, KFINTECH, PERSISTENT) 
- ✅ **100% Success Rate**: All 70 stocks and 4 benchmarks processing successfully with 0 failures
- ✅ **Three REST Endpoints**: /stock/metrics, /watchlist/metrics, /currency/usdinr all working correctly
- ✅ **Stock Metrics Engine**: LTP, 50/150/200 DMA calculations, 52W High/Low, 7D High, peak_7d_date, drawdown %, risk alerts
- ✅ **Production Deployment**: requirements.txt and Procfile configured for Render deployment
- ✅ **Server Configuration**: FastAPI server running successfully on port 8000 with proper logging

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Framework
The application uses FastAPI as the web framework, chosen for its high performance, automatic API documentation generation, and strong typing support. FastAPI provides built-in request validation, serialization, and OpenAPI schema generation, making it ideal for creating robust REST APIs.

### Data Processing Layer
The system leverages pandas for data manipulation and analysis operations. This choice enables efficient handling of time-series stock data, complex calculations, and data transformations. The pandas DataFrame structure is well-suited for financial data analysis and integrates seamlessly with the yfinance library.

### Stock Data Architecture
The application implements a category-based watchlist system with sector benchmarks. The WATCHLIST_CATEGORIES structure organizes 70 NSE stocks into 5 growth sectors: Platform/Fintech (18 stocks), Healthcare (15 stocks), IT Services (8 stocks), Consumption (15 stocks), and Financial Services (14 stocks). Each sector (except Platform/Fintech) includes a benchmark index (HEALTHIETF.NS, ^CNXIT, AXISCETF.NS, FINIETF.NS) for performance comparison. The /watchlist/metrics endpoint returns grouped data showing each sector's benchmark alongside its stocks, enabling easy sector-level analysis and stock-to-benchmark comparisons.

### Technical Analysis Engine
The system includes functionality for calculating technical indicators, specifically moving averages. The architecture supports window-based calculations on historical price data, with error handling for insufficient data scenarios. This modular approach allows for easy extension with additional technical indicators.

### Error Handling and Logging
The application implements comprehensive error handling with structured logging using Python's built-in logging module. This ensures proper error tracking and debugging capabilities, which is crucial for a financial data service where data integrity is paramount.

### API Design
The REST API follows standard HTTP conventions and provides JSON responses. The FastAPI framework automatically generates OpenAPI documentation, making the API self-documenting and easy to integrate with frontend applications or other services.

## External Dependencies

### Yahoo Finance Integration
The application uses the yfinance library as its primary data source for stock market information. This integration provides access to real-time and historical stock data, including price movements, trading volumes, and other market metrics. Yahoo Finance was chosen for its comprehensive coverage of Indian markets and reliable data quality.

### Data Processing Libraries
- **pandas**: Core data manipulation and analysis library for handling time-series financial data
- **FastAPI**: Modern web framework for building high-performance APIs with automatic documentation
- **uvicorn**: ASGI server for running the FastAPI application in production

### Market Data Scope
The system specifically targets NSE (National Stock Exchange of India) listed securities, using the ".NS" suffix for ticker symbols. This focus ensures consistent data formatting and reduces complexity while covering the most important segment of the Indian equity market.