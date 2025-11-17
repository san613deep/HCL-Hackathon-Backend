# HCL Hackathon - <Project Name>

## Tech Stack
- Backend: FastAPI (Python)
- Database: MongoDB Atlas
- Frontend: React (optional)
- Deployment: (fill if deployed)

## Setup (local)
1. python -m venv venv
2. venv\Scripts\activate
3. pip install -r requirements.txt
4. set MONGO_URI="your-uri"  (or create .env)
5. uvicorn main:app --reload

## API Endpoints
- GET  /api/tasks
- GET  /api/tasks/{id}
- POST /api/tasks
- PUT  /api/tasks/{id}
- DELETE /api/tasks/{id}

## Notes
- Swagger UI: http://127.0.0.1:8000/docs
- Frontend runs on http://localhost:3000
