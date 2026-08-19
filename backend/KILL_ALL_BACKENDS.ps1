# Simple script to kill all backends on port 8000

Write-Host "Killing all Python processes on port 8000..." -ForegroundColor Yellow

# Kill by specific PIDs we know about
Stop-Process -Id 17844 -Force -ErrorAction SilentlyContinue
Stop-Process -Id 26124 -Force -ErrorAction SilentlyContinue
Stop-Process -Id 12452 -Force -ErrorAction SilentlyContinue
Stop-Process -Id 17768 -Force -ErrorAction SilentlyContinue

Write-Host "Done! Wait 3 seconds..." -ForegroundColor Green
Start-Sleep -Seconds 3

Write-Host "Checking if port 8000 is free..." -ForegroundColor Yellow
$check = netstat -ano | Select-String ":8000" | Select-String "LISTENING"

if ($check) {
    Write-Host "WARNING: Port still occupied!" -ForegroundColor Red
    Write-Host $check
} else {
    Write-Host "SUCCESS: Port 8000 is free!" -ForegroundColor Green
    Write-Host "`nNow run: uvicorn app.main:app --reload" -ForegroundColor Cyan
}
