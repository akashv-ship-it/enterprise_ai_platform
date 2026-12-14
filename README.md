# Enterprise AI Platform

An AI-powered enterprise customer intelligence platform built using Python, FastAPI, React and AI technologies.

## Features

- RAG-based document search
- AI chatbot with conversation memory
- AI agent with approval workflow
- Document analysis
- Customer churn prediction
- Revenue prediction
- Ticket classification
- Sentiment, priority and intent detection
- Data analytics and visualization
- API key authentication
- Rate limiting
- React dashboard

## Tech Stack

### Backend
- Python
- FastAPI
- PostgreSQL
- Qdrant
- SQLAlchemy
- Scikit-learn
- Google Gemini
- Hugging Face Transformers

### Frontend
- React
- Vite
- JavaScript
- Axios
- CSS

## Requirements

- Python
- Node.js and npm
- Docker Desktop

## Backend Setup

1. Create virtual environment:

   python -m venv venv

2. Activate environment:

   .\venv\Scripts\Activate.ps1

3. Install dependencies:

   pip install -r requirements.txt

4. Configure environment variables in `.env`.

5. Start database containers:

   docker start qdrant-db
   docker start pgvector-db

6. Start backend:

   uvicorn app.main:app --host 127.0.0.1 --port 8000

## Frontend Setup

Open another terminal:

1. Navigate to frontend:

   cd frontend

2. Install dependencies:

   npm install

3. Start frontend:

   npm run dev

## Application URLs

Frontend:
http://localhost:5173

Backend:
http://127.0.0.1:8000

API Documentation:
http://127.0.0.1:8000/docs

Health Check:
http://127.0.0.1:8000/health
