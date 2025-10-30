# Complete Test Script - Python for GCP Local
# Run this script to test all modules

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  COMPLETE TEST - Python for GCP Local" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

$baseDir = "c:\Users\Alejandro\Documents\Cosas_Universidad\Doble_Titulo\Dasci_Brest\Programas Python\Python_for_GCP\Local_Version"

# TEST 1: BigQuery Local
Write-Host "============================================" -ForegroundColor Green
Write-Host " TEST 1: BigQuery Local" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""

Set-Location "$baseDir\BigQuery_Local"
python main.py

Write-Host ""
Write-Host "[OK] BigQuery Local completed!" -ForegroundColor Green
Write-Host ""
Read-Host "Press Enter to continue"

# TEST 2: BigTable Local
Write-Host "============================================" -ForegroundColor Green
Write-Host " TEST 2: BigTable Local" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""

Set-Location "$baseDir\BigTable_Local"
python load_ts_data.py

Write-Host ""
Write-Host "[OK] BigTable Local completed!" -ForegroundColor Green
Write-Host ""
Read-Host "Press Enter to continue"

# TEST 3: Infrastructure Local
Write-Host "============================================" -ForegroundColor Green
Write-Host " TEST 3: Infrastructure Local" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""

Set-Location "$baseDir\Infrastructure_Local"
python main.py

Write-Host ""
Write-Host "[OK] Infrastructure Local completed!" -ForegroundColor Green
Write-Host ""
Read-Host "Press Enter to continue"

# FINAL SUMMARY
Set-Location $baseDir
Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host " GENERATED FILES SUMMARY" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Databases:" -ForegroundColor Yellow
Get-ChildItem -Recurse -Filter "*.db" | ForEach-Object {
    $sizeKB = [math]::Round($_.Length / 1KB, 2)
    Write-Host "   $($_.Name) - $sizeKB KB" -ForegroundColor White
}

Write-Host ""
Write-Host "CSV files:" -ForegroundColor Yellow
$csvCount = (Get-ChildItem -Path "data" -Recurse -Filter "*.csv" -ErrorAction SilentlyContinue).Count
Write-Host "   Total: $csvCount files" -ForegroundColor White

Write-Host ""
Write-Host "Buckets created:" -ForegroundColor Yellow
Get-ChildItem -Path "data\buckets" -Directory -ErrorAction SilentlyContinue | ForEach-Object {
    Write-Host "   - $($_.Name)" -ForegroundColor White
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Green
Write-Host " [OK] ALL TESTS COMPLETED!" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "   1. Open .db databases with DB Browser for SQLite" -ForegroundColor White
Write-Host "   2. Check CSVs in: data\source and data\destination" -ForegroundColor White
Write-Host "   3. Read JSON: Infrastructure_Local\infrastructure_state.json" -ForegroundColor White
Write-Host "   4. Modify the scripts and experiment!" -ForegroundColor White
Write-Host ""

Read-Host "Press Enter to exit"
