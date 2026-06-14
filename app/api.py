from flask import Flask, jsonify, request

from app.database import fetch_analyses, init_db, insert_analysis
from app.sentiment import analyze_sentiment


def create_app() -> Flask:
    app = Flask(__name__)
    init_db()

    @app.get("/")
    def home():
        return jsonify(
            {
                "app": "FinSentinel",
                "message": "Financial sentiment analysis API is running.",
                "endpoints": ["/health", "/analyze", "/history"],
            }
        )

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.post("/analyze")
    def analyze():
        payload = request.get_json(silent=True) or {}

        text = payload.get("text", "")
        ticker = payload.get("ticker")

        try:
            result = analyze_sentiment(text)
            analysis_id = insert_analysis(text=text, ticker=ticker, result=result)

            return jsonify(
                {
                    "id": analysis_id,
                    "text": text,
                    "ticker": ticker,
                    **result,
                }
            )
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400

    @app.get("/history")
    def history():
        limit = request.args.get("limit", default=100, type=int)
        return jsonify(fetch_analyses(limit=limit))

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
