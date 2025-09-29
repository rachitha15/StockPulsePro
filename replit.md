# replit.md

## Overview

This is a fully functional REST API service built with FastAPI that provides comprehensive Indian stock market metrics and analytics. The application serves three main endpoints for stock data analysis, focuses on tracking a predefined watchlist of major NSE (National Stock Exchange) stocks, fetches real-time and historical data from Yahoo Finance, and performs advanced technical analysis calculations. It's production-ready and designed to serve as a backend service for Custom GPTs and stock market monitoring applications.

## Recent Changes (September 29, 2025)

- ✅ **Complete FastAPI Backend**: Created main.py with full implementation of all required endpoints
- ✅ **Three REST Endpoints**: /stock/metrics, /watchlist/metrics, /currency/usdinr all working correctly
- ✅ **Stock Metrics Engine**: LTP, 50/150/200 DMA calculations, 52W High/Low, 7D High, drawdown %, risk alerts
- ✅ **Production Deployment**: requirements.txt and Procfile configured for Render deployment
- ✅ **Server Configuration**: FastAPI server running successfully on port 8000 with proper logging
- ✅ **Testing Complete**: All endpoints tested and returning accurate JSON data
- ✅ **Architect Reviewed**: Code quality and requirements compliance verified

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Framework
The application uses FastAPI as the web framework, chosen for its high performance, automatic API documentation generation, and strong typing support. FastAPI provides built-in request validation, serialization, and OpenAPI schema generation, making it ideal for creating robust REST APIs.

### Data Processing Layer
The system leverages pandas for data manipulation and analysis operations. This choice enables efficient handling of time-series stock data, complex calculations, and data transformations. The pandas DataFrame structure is well-suited for financial data analysis and integrates seamlessly with the yfinance library.

### Stock Data Architecture
The application implements a ticker-based system focusing on NSE (National Stock Exchange) stocks. A predefined watchlist of major Indian stocks is hardcoded, including blue-chip companies like HDFC Bank, Reliance, Infosys, and TCS. This approach ensures consistent data quality and reduces API complexity by limiting the scope to well-established securities.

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