import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

from app.database import fetch_analyses, insert_analysis  # noqa: E402
from app.sentiment import analyze_sentiment  # noqa: E402

st.set_page_config(
    page_title="FinSentinel",
    page_icon="📈",
    layout="wide",
)

st.title("📈 FinSentinel")
st.subheader("Financial Sentiment Analysis Dashboard")

st.markdown(
    """
This dashboard analyzes financial news sentiment and stores results in SQLite.

Current pipeline:

**Text input → Sentiment model → SQLite → Streamlit dashboard**
"""
)

with st.form("sentiment_form"):
    text = st.text_area(
        "Financial headline, paragraph or full article",
        value="Apple shares rise after stronger than expected quarterly profits.",
        height=220,
    )
    ticker = st.text_input("Optional ticker", value="AAPL")
    submitted = st.form_submit_button("Analyze sentiment")

if submitted:
    result = analyze_sentiment(text)
    analysis_id = insert_analysis(text=text, ticker=ticker or None, result=result)

    st.success(f"Analysis saved with ID: {analysis_id}")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Sentiment", result["sentiment"].upper())
    col2.metric("Confidence", f"{result['confidence']:.2%}")
    col3.metric("Model", result["model"])
    col4.metric("Chunks analyzed", result.get("chunks_analyzed", 1))

    st.write("Scores")
    st.json(result["scores"])

st.divider()

st.header("Stored analyses")

rows = fetch_analyses(limit=200)

if not rows:
    st.info("No analyses stored yet.")
else:
    df = pd.DataFrame(rows)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total analyses", len(df))
    col2.metric("Positive", int((df["sentiment"] == "positive").sum()))
    col3.metric("Negative", int((df["sentiment"] == "negative").sum()))

    sentiment_counts = (
        df["sentiment"]
        .value_counts()
        .reset_index()
    )
    sentiment_counts.columns = ["sentiment", "count"]

    fig = px.bar(
        sentiment_counts,
        x="sentiment",
        y="count",
        title="Sentiment distribution",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        df[
            [
                "created_at",
                "ticker",
                "sentiment",
                "confidence",
                "text",
            ]
        ],
        use_container_width=True,
    )
