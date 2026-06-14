---
title: FinSentinel
emoji: 📈
colorFrom: blue
colorTo: red
sdk: docker
app_port: 7860
pinned: false
---

# FinSentinel

FinSentinel is a university project for financial sentiment analysis.

The project follows a progressive pipeline:

1. Flask API
2. SQLite storage
3. Financial sentiment model layer inspired by FinBERT
4. Streamlit dashboard
5. Tests and GitHub Actions CI
6. Optional Hugging Face Spaces deployment

## Scientific inspiration

The project adaptation is inspired by:

- Dong, Z., Fan, X., & Peng, Z. (2024). FNSPID: A Comprehensive Financial News Dataset in Time Series.
- Araci, D. (2019). FinBERT: Financial Sentiment Analysis with Pre-trained Language Models.

The current app analyzes financial text sentiment. The proposed research-based adaptation extends it toward time-aligned news and stock market reaction analysis.

## Setup

Run:

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

## Optional FinBERT dependencies

Run:

pip install -r requirements-ml.txt
export USE_FINBERT=true

## Run Flask API

Run:

python -m app.api

Open:

http://127.0.0.1:5000

## Run Streamlit dashboard

Run:

streamlit run web/dashboard.py

## Run tests

Run:

pytest -q

## Run linting

Run:

ruff check .

## Current pipeline

Financial text
    ↓
Sentiment model
    ↓
SQLite database
    ↓
Streamlit dashboard

## Research-based adapted pipeline

Financial news + ticker
    ↓
Sentiment classification
    ↓
Time alignment with stock prices
    ↓
Market reaction calculation
    ↓
Dashboard with sentiment and price movement
