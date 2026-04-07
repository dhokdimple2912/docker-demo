FROM python:3.10
WORKDIR /app
COPY . .
Run pip install -r requirements.txt
CMD bash -c "uvicorn backend.main:app --host 0.0.0.0 --port 8000 & streamlit run frontend/app.py --server.address 0.0.0.0"