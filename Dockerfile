FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt requirements-ml.txt ./

RUN pip install --no-cache-dir     -r requirements.txt     -r requirements-ml.txt

COPY . .

RUN mkdir -p data

ENV USE_FINBERT=true
ENV STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

EXPOSE 7860

CMD ["streamlit", "run", "web/dashboard.py",      "--server.address=0.0.0.0",      "--server.port=7860",      "--server.headless=true"]
