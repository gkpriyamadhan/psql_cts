# Restart Backend Script
# This script cleanly stops and restarts the FastAPI backend

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  VBC Backend Restart Script" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Step 1: Find all processes on port 8000
Write-Host "Checking for processes on port 8000..." -ForegroundColor Yellow
$listeningProcs = netstat -ano | Select-String ":8000" | Select-String "LISTENING"

if ($listeningProcs) {
    Write-Host "Found processes on port 8000" -ForegroundColor Yellow
    
    # Extract unique PIDs
    $pids = @()
    foreach ($line in $listeningProcs) {
        $parts = $line -split '\s+'
        $pid = $parts[-1]
        if ($pid -match '^\d+$' -and $pids -notcontains $pid) {
            $pids += $pid
        }
    }
    
    # Stop each process
    foreach ($pid in $pids) {
        Write-Host "Stopping process $pid..." -ForegroundColor Red
        try {
            Stop-Process -Id $pid -Force -ErrorAction Stop
            Write-Host "Stopped process $pid" -ForegroundColor Green
        } catch {
            Write-Host "Could not stop process $pid (may already be stopped)" -ForegroundColor Yellow
        }
    }
    
    Write-Host "`nWaiting for ports to free up..." -ForegroundColor Yellow
    Start-Sleep -Seconds 3
} else {
    Write-Host "Port 8000 is free" -ForegroundColor Green
}

# Step 2: Verify port is free
Write-Host "`nVerifying port 8000 is available..." -ForegroundColor Yellow
$stillListening = netstat -ano | Select-String ":8000" | Select-String "LISTENING"

if ($stillListening) {
    Write-Host "Port 8000 is still in use!" -ForegroundColor Red
    Write-Host "Try closing all Python windows and run this script again." -ForegroundColor Yellow
    exit 1
}

Write-Host "Port 8000 is ready" -ForegroundColor Green

# Step 3: Start backend
Write-Host "`nStarting FastAPI backend..." -ForegroundColor Green
Write-Host "Backend will run on: http://127.0.0.1:8000" -ForegroundColor Cyan
Write-Host "Swagger UI: http://127.0.0.1:8000/docs" -ForegroundColor Cyan
Write-Host "`nWatch for request logs below:" -ForegroundColor Yellow
Write-Host "========================================`n" -ForegroundColor Cyan

# Activate virtual environment and start uvicorn
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload
