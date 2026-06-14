import math
import os
from functools import lru_cache
from typing import Any

POSITIVE_WORDS = {
    "gain",
    "gains",
    "growth",
    "profit",
    "profits",
    "beat",
    "beats",
    "strong",
    "surge",
    "surges",
    "rise",
    "rises",
    "up",
    "bullish",
    "record",
    "expansion",
    "upgrade",
    "outperform",
    "recovery",
    "positive",
}

NEGATIVE_WORDS = {
    "loss",
    "losses",
    "drop",
    "drops",
    "fall",
    "falls",
    "down",
    "decline",
    "declines",
    "weak",
    "miss",
    "misses",
    "risk",
    "risks",
    "debt",
    "lawsuit",
    "crisis",
    "bearish",
    "cut",
    "cuts",
    "negative",
    "inflation",
}


def _softmax(values: list[float]) -> list[float]:
    max_value = max(values)
    exp_values = [math.exp(value - max_value) for value in values]
    total = sum(exp_values)
    return [value / total for value in exp_values]


def _keyword_financial_sentiment(text: str) -> dict[str, Any]:
    tokens = {
        word.strip(".,;:!?()[]{}'\"").lower()
        for word in text.split()
    }

    positive_hits = len(tokens.intersection(POSITIVE_WORDS))
    negative_hits = len(tokens.intersection(NEGATIVE_WORDS))

    raw_positive = 1.0 + positive_hits
    raw_negative = 1.0 + negative_hits
    raw_neutral = 2.0 if positive_hits == negative_hits else 1.0

    positive, neutral, negative = _softmax(
        [raw_positive, raw_neutral, raw_negative]
    )

    scores = {
        "positive": round(positive, 4),
        "neutral": round(neutral, 4),
        "negative": round(negative, 4),
    }

    sentiment = max(scores, key=scores.get)

    return {
        "sentiment": sentiment,
        "confidence": scores[sentiment],
        "scores": scores,
        "model": "keyword-financial-baseline",
        "chunks_analyzed": 1,
    }


@lru_cache(maxsize=1)
def _load_finbert_pipeline():
    from transformers import pipeline

    return pipeline(
        task="text-classification",
        model="ProsusAI/finbert",
        top_k=None,
    )


def _split_into_chunks(text: str, tokenizer, max_tokens: int = 500):
    token_ids = tokenizer.encode(text, add_special_tokens=False)
    chunks = []

    for start in range(0, len(token_ids), max_tokens):
        chunk_ids = token_ids[start:start + max_tokens]
        chunks.append((tokenizer.decode(chunk_ids), len(chunk_ids)))

    return chunks


def _finbert_sentiment(text: str) -> dict[str, Any]:
    classifier = _load_finbert_pipeline()
    chunks = _split_into_chunks(text, classifier.tokenizer)

    totals = {"positive": 0.0, "neutral": 0.0, "negative": 0.0}
    total_tokens = 0

    for chunk_text, token_count in chunks:
        output = classifier(chunk_text, truncation=True)[0]

        for item in output:
            label = item["label"].lower()
            if label in totals:
                totals[label] += float(item["score"]) * token_count

        total_tokens += token_count

    scores = {
        label: round(value / total_tokens, 4)
        for label, value in totals.items()
    }
    sentiment = max(scores, key=scores.get)

    return {
        "sentiment": sentiment,
        "confidence": scores[sentiment],
        "scores": scores,
        "model": "ProsusAI/finbert",
        "chunks_analyzed": len(chunks),
    }


def analyze_sentiment(text: str) -> dict[str, Any]:
    if not text or not text.strip():
        raise ValueError("Text must not be empty.")

    use_finbert = os.getenv("USE_FINBERT", "true").lower() == "true"

    if use_finbert:
        try:
            return _finbert_sentiment(text)
        except Exception as exc:
            result = _keyword_financial_sentiment(text)
            result["warning"] = f"FinBERT unavailable, fallback used: {exc}"
            return result

    return _keyword_financial_sentiment(text)
