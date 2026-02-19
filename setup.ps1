# setup.ps1

Write-Host "Starting FastAPI Motor MongoDB Demo Setup..." -ForegroundColor Cyan

# 1. Check for Prerequisites
if (-not (Get-Command docker-compose -ErrorAction SilentlyContinue)) {
    Write-Error "Docker Compose not found. Please install Docker Desktop."
    exit 1
}

# 2. Build and Run Docker Containers
Write-Host "`nBuilding and creating Docker containers..." -ForegroundColor Yellow
docker-compose down
docker-compose up --build -d

if ($LASTEXITCODE -ne 0) {
    Write-Error "Failed to start Docker containers."
    exit 1
}
Write-Host "Docker containers started successfully." -ForegroundColor Green

# 3. Wait for API to be ready
Write-Host "`nWaiting for API to be ready..." -ForegroundColor Yellow
$retryCount = 0
$maxRetries = 30
$apiReady = $false

while ($retryCount -lt $maxRetries) {
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:8000/" -Method Get -ErrorAction Stop
        if ($response.StatusCode -eq 200) {
            $apiReady = $true
            break
        }
    }
    catch {
        Start-Sleep -Seconds 2
        $retryCount++
        Write-Host "." -NoNewline
    }
}

if (-not $apiReady) {
    Write-Error "`nAPI failed to start within timeout."
    exit 1
}
Write-Host "`nAPI is up and running!" -ForegroundColor Green

# 4. Setup Python Environment used for Client/Verification
# Check if venv exists, if not create it
if (-not (Test-Path "venv")) {
    Write-Host "`nCreating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
}

# Install client dependencies
Write-Host "`nInstalling client dependencies..." -ForegroundColor Yellow
.\venv\Scripts\python.exe -m pip install -r requirements.txt

# 5. Run Verification Script
Write-Host "`nRunning verification script..." -ForegroundColor Yellow
.\venv\Scripts\python.exe verification_script.py

if ($LASTEXITCODE -ne 0) {
    Write-Error "Verification script failed."
    exit 1
}
Write-Host "Verification successful!" -ForegroundColor Green

# 6. Launch GUI Client
Write-Host "`nLaunching GUI Client..." -ForegroundColor Yellow
Start-Process -FilePath ".\venv\Scripts\python.exe" -ArgumentList "gui_client.py" -NoNewWindow

Write-Host "`nSetup Complete! You can now use the GUI client." -ForegroundColor Cyan
