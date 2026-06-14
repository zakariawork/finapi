from app.sentiment import analyze_sentiment


def test_positive_sentiment():
    result = analyze_sentiment(
        "The company reports strong growth and record profits."
    )

    assert result["sentiment"] == "positive"
    assert result["confidence"] > 0


def test_negative_sentiment():
    result = analyze_sentiment(
        "The stock falls after weak results and rising debt risk."
    )

    assert result["sentiment"] == "negative"
    assert result["confidence"] > 0


def test_empty_text_raises_error():
    try:
        analyze_sentiment("")
    except ValueError as exc:
        assert "must not be empty" in str(exc)
    else:
        raise AssertionError("Expected ValueError")
