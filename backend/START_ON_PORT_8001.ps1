# Start backend on port 8001 (avoiding port 8000 conflict)

Write-Host "Starting backend on port 8001..." -ForegroundColor Green
Write-Host "Backend will run on: http://127.0.0.1:8001" -ForegroundColor Cyan
Write-Host "Swagger UI: http://127.0.0.1:8001/docs" -ForegroundColor Cyan
Write-Host "`nWatch for request logs below:`n" -ForegroundColor Yellow

.\venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8001
