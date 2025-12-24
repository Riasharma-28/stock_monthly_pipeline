# Monthly Stock Data Engineering Pipeline

## Overview
This project transforms high-frequency daily stock price data into monthly-level summaries and computes commonly used technical indicators to analyze long-term trends. The pipeline demonstrates core data engineering concepts such as time-series resampling, aggregation, rolling window calculations, exponential smoothing, and data partitioning using Pandas.

## Input Data
- Daily OHLC stock price data for 10 tickers
- Time period: 2 years
- Source: Provided GitHub dataset

## Transformations Performed
### Monthly Aggregation
- Open: First trading day of the month
- Close: Last trading day of the month
- High: Maximum price in the month
- Low: Minimum price in the month

### Technical Indicators
Calculated on **monthly closing prices**:
- SMA 10
- SMA 20
- EMA 10
- EMA 20

## Output
- 10 CSV files (one per ticker)
- Each file contains 24 rows (24 months)
- Naming format: `result_<TICKER>.csv`

## Assumptions
- Dataset has no missing dates within a trading month
- Monthly frequency uses calendar month-end
- Initial SMA/EMA values may be NaN due to window size

