# Modern Market Predictor: AI-Powered Financial Forecasting Engine

**A Full-Stack AI Platform combining FinBERT Sentiment Analysis with LSTM Stock Prediction.**

This project integrates **Deep Learning (LSTM)** for time-series forecasting with **NLP (FinBERT & Groq AI)** to analyze financial news sentiment. It provides real-time investment insights by dynamically weighing technical price trends against market news sentiment.

---

## 🚨 The Problem

- **Data Overload:** Investors face an overwhelming volume of real-time data, leading to delayed decisions.
- **Sentiment Complexity:** Extracting accurate market sentiment from unstructured news is complex and error-prone.
- **Disconnected Tools:** Most tools offer either technical analysis OR news sentiment, but rarely both in a unified system.

---

## 🛠️ Solution Approach

- **Hybrid Analysis Engine:** Combines quantitative data (price history) with qualitative data (news sentiment).
- **FinBERT Sentiment Extraction:** Utilizes a specialized NLP model trained on **1.4M financial headlines** to classify market news as **Bullish, Bearish, or Neutral**.
- **LSTM Time-Series Forecasting:** A Long Short-Term Memory (LSTM) network trained on historical Nifty 50 data to predict future price trends.
- **Groq AI Integration:** Uses **Llama-3 (via Groq)** to generate human-readable investment summaries and actionable insights.

---

## 🏗️ System Architecture

1.  **Data Layer:**
    - Fetches real-time financial data via **Yahoo Finance (yfinance)**.
    - Includes a **Synthetic Data Generator** to ensure system reliability even during API rate limits.

2.  **NLP & AI Layer:**
    - **FinBERT:** For sentiment scoring of financial news.
    - **Groq Llama-3:** For generating "Executive Summaries" of market conditions.

3.  **Forecasting Layer:**
    - **LSTM Models:** Individual deep learning models trained for major Indian stocks (WIPRO, HDFCBANK, RELIANCE, etc.).
    - **Dynamic Weighting:** A custom algorithm that adjusts the influence of Sentiment vs. Technicals based on market volatility.

4.  **Application Layer:**
    - **Backend:** Python Flask API with real-time endpoints.
    - **Frontend:** React + Vite dashboard with interactive Recharts.

---

## 🚀 Key Features

✅ **Dual-Core Analysis:** Simultaneous technical (Price) and fundamental (News) analysis.
✅ **Real-Time Sentiment Meter:** Visual gauge showing live market emotion.
✅ **7-Day Price Forecast:** AI-generated price trajectory for the upcoming week.
✅ **Smart Executive Summaries:** AI-written explanations of *why* a stock is moving.
✅ **Source Verification:** Citations for every news article used in the analysis to ensure trust.
✅ **Interactive Dashboard:** Clean, modern UI built with React and Tailwind CSS.

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10+
- Node.js & npm
- Git

### 1️⃣ Clone the Repository
```bash
git clone [https://github.com/amadokjo/Modern-Market-Predictor.git](https://github.com/amadokjo/Modern-Market-Predictor.git)
cd Modern-Market-Predictor