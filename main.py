from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
import logging

app = FastAPI(
    title="India Stock Watchlist API",
    description="REST API for Indian stock metrics using Yahoo Finance",
    version="1.0.0"
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Comprehensive NSE watchlist organized by categories with benchmarks
WATCHLIST_CATEGORIES = {
    "Platform/Fintech": {
        "benchmark": None,  # No benchmark for this category
        "stocks": [
            "SWIGGY.NS", "ETERNAL.NS", "NYKAA.NS", "POLICYBZR.NS", "DELHIVERY.NS", 
            "ANGELONE.NS", "CAMS.NS", "KFINTECH.NS", "CDSL.NS", 
            "BSE.NS", "MCX.NS", "JIOFIN.NS", "NUVAMA.NS", "MOTILALOFS.NS", 
            "360ONE.NS", "HDFCAMC.NS", "UTIAMC.NS", "NAM-INDIA.NS"
        ]
    },
    "Healthcare": {
        "benchmark": "HEALTHIETF.NS",
        "stocks": [
            "APOLLOHOSP.NS", "MAXHEALTH.NS", "FORTIS.NS", "MEDANTA.NS", "NH.NS", 
            "ASTERDM.NS", "KIMS.NS", "LALPATHLAB.NS", "SYNGENE.NS", "RAINBOW.NS", 
            "METROPOLIS.NS", "SUVEN.NS", "THYROCARE.NS", "GODIGIT.NS", "NETWEB.NS"
        ]
    },
    "IT Services": {
        "benchmark": "^CNXIT",
        "stocks": [
            "BSOFT.NS", "HCLTECH.NS", "PERSISTENT.NS", "COFORGE.NS", 
            "KPITTECH.NS", "CYIENT.NS", "AFFLE.NS", "NEWGEN.NS"
        ]
    },
    "Consumption": {
        "benchmark": "AXISCETF.NS",
        "stocks": [
            "HINDUNILVR.NS", "NESTLEIND.NS", "COLPAL.NS", "GODREJCP.NS", "BRITANNIA.NS", 
            "MARICO.NS", "BHARTIARTL.NS", "PVRINOX.NS", "KALYANKJIL.NS", "DIXON.NS", 
            "TRENT.NS", "JUBLFOOD.NS", "INDHOTEL.NS", "VOLTAS.NS", "BLUESTARCO.NS"
        ]
    },
    "Financial Services": {
        "benchmark": "FINIETF.NS",
        "stocks": [
            "ABCAPITAL.NS", "LTF.NS", "TVSMOTOR.NS", "BAJFINANCE.NS", "CHOLAFIN.NS", 
            "SHRIRAMFIN.NS", "HDFCLIFE.NS", "ICICIGI.NS", "STARHEALTH.NS", "SUNDARMFIN.NS",
            "BAJAJHFL.NS", "BAJAJHLDNG.NS", "SBICARD.NS", "LICHSGFIN.NS"
        ]
    }
}

def get_stock_data(ticker: str) -> pd.DataFrame:
    """Fetch 1 year of stock data using yfinance"""
    try:
        stock = yf.Ticker(ticker)
        # Fetch 1 year of data
        data = stock.history(period="1y")
        if data.empty:
            raise ValueError(f"No data found for ticker {ticker}")
        return data
    except Exception as e:
        logger.error(f"Error fetching data for {ticker}: {str(e)}")
        raise

def calculate_moving_average(data: pd.Series, window: int) -> Optional[float]:
    """Calculate moving average for given window"""
    if len(data) < window:
        return None
    ma_series = data.rolling(window=window).mean()
    return round(float(ma_series.iloc[-2]), 2)

def calculate_stock_metrics(ticker: str) -> Dict[str, Any]:
    """Calculate all stock metrics for a given ticker using previous trading day close"""
    try:
        data = get_stock_data(ticker)
        
        if data.empty:
            raise ValueError(f"No data available for {ticker}")
        
        close_prices = data['Close'].copy()
        
        # Previous trading day closing price (LTP)
        ltp = round(float(close_prices.iloc[-2]), 2)
        
        # Moving averages (calculated up to previous day)
        dma_50 = calculate_moving_average(close_prices, 50)
        dma_150 = calculate_moving_average(close_prices, 150)
        dma_200 = calculate_moving_average(close_prices, 200)
        
        # 52-week high and low (last 252 trading days, excluding current day)
        last_252_days = close_prices.iloc[:-1].tail(min(252, len(close_prices) - 1))
        high_52w = round(last_252_days.max(), 2)
        low_52w = round(last_252_days.min(), 2)
        
        # 7-day high (last 7 trading days, excluding current day)
        last_7_days = close_prices.iloc[:-1].tail(min(7, len(close_prices) - 1))
        high_7d = round(last_7_days.max(), 2)
        
        # Date when 7-day high occurred
        peak_7d_date = pd.Timestamp(last_7_days.idxmax()).strftime("%Y-%m-%d")
        
        # Drawdown percentage from 7-day high
        drawdown_pct = round(((high_7d - ltp) / high_7d) * 100, 2) if high_7d > 0 else 0
        
        # Risk alert flag (true if drawdown >= 5%)
        risk_alert = drawdown_pct >= 5.0
        
        # Previous trading day date
        last_updated = pd.Timestamp(data.index[-2]).strftime("%Y-%m-%d")
        
        return {
            "ticker": ticker,
            "ltp": ltp,
            "dma_50": dma_50,
            "dma_150": dma_150,
            "dma_200": dma_200,
            "high_52w": high_52w,
            "low_52w": low_52w,
            "high_7d": high_7d,
            "peak_7d_date": peak_7d_date,
            "drawdown_pct": drawdown_pct,
            "risk_alert": bool(risk_alert),
            "last_updated": last_updated
        }
    
    except Exception as e:
        logger.error(f"Error calculating metrics for {ticker}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing ticker {ticker}: {str(e)}")

@app.get("/")
def root():
    """Root endpoint with API information"""
    return {
        "message": "India Stock Watchlist API",
        "version": "1.0.0",
        "endpoints": {
            "/stock/metrics": "Get metrics for a single stock ticker",
            "/watchlist/metrics": "Get metrics for predefined watchlist",
            "/currency/usdinr": "Get USD/INR exchange rate"
        }
    }

@app.get("/stock/metrics")
def get_stock_metrics(ticker: str = Query(..., description="Stock ticker symbol (e.g., HDFCBANK.NS)")):
    """Get stock metrics for a specific ticker"""
    try:
        # Validate ticker format
        if not ticker:
            raise HTTPException(status_code=400, detail="Ticker parameter is required")
        
        metrics = calculate_stock_metrics(ticker.upper())
        return JSONResponse(content=metrics)
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error in get_stock_metrics: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/watchlist/metrics")
def get_watchlist_metrics():
    """Get stock metrics for all tickers in the predefined watchlist, grouped by category with benchmarks"""
    try:
        grouped_metrics = {}
        failed_tickers = []
        total_stocks = 0
        total_benchmarks = 0
        
        for category, category_data in WATCHLIST_CATEGORIES.items():
            category_stocks = []
            benchmark_data = None
            
            # Process benchmark if available
            if category_data["benchmark"]:
                try:
                    benchmark_data = calculate_stock_metrics(category_data["benchmark"])
                    total_benchmarks += 1
                except Exception as e:
                    logger.warning(f"Failed to get benchmark for {category}: {str(e)}")
                    failed_tickers.append(category_data["benchmark"])
            
            # Process stocks in this category
            for ticker in category_data["stocks"]:
                try:
                    metrics = calculate_stock_metrics(ticker)
                    category_stocks.append(metrics)
                    total_stocks += 1
                except Exception as e:
                    logger.warning(f"Failed to get metrics for {ticker}: {str(e)}")
                    failed_tickers.append(ticker)
            
            # Add category to grouped response
            grouped_metrics[category] = {
                "benchmark": benchmark_data,
                "stocks": category_stocks,
                "stock_count": len(category_stocks)
            }
        
        response = {
            "grouped_metrics": grouped_metrics,
            "total_stocks": total_stocks,
            "total_benchmarks": total_benchmarks,
            "failed_tickers": failed_tickers if failed_tickers else []
        }
        
        return JSONResponse(content=response)
    
    except Exception as e:
        logger.error(f"Error in get_watchlist_metrics: {str(e)}")
        raise HTTPException(status_code=500, detail="Error fetching watchlist metrics")

@app.get("/currency/usdinr")
def get_usdinr_rate():
    """Get previous trading day USD/INR exchange rate"""
    try:
        # Fetch USD/INR rate using Yahoo Finance
        currency_ticker = "USDINR=X"
        currency = yf.Ticker(currency_ticker)
        
        # Get 5 days of data to ensure we have previous day
        data = currency.history(period="5d")
        
        if data.empty:
            raise ValueError("No currency data available")
        
        # Get the previous trading day close price
        latest_rate = round(data['Close'].iloc[-2], 4)
        last_updated = pd.Timestamp(data.index[-2]).strftime("%Y-%m-%d")
        
        return JSONResponse(content={
            "pair": "USD/INR",
            "rate": latest_rate,
            "last_updated": last_updated
        })
    
    except Exception as e:
        logger.error(f"Error fetching USD/INR rate: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error fetching currency data: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)