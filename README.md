# Stock Tracker

Indian market indices tracker — Angular frontend + FastAPI backend.

## Running locally

### Backend
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
ng serve --open
```

Open http://localhost:4200
