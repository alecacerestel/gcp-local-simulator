@echo off
:menu
cls
echo ====================================
echo  MENU - Local GCP Simulators
echo ====================================
echo.
echo 1. BigQuery Local (Database)
echo 2. BigTable Local (Time series)
echo 3. Infrastructure Local (Networks, VMs, Storage)
echo 4. View generated files
echo 5. Clean everything and start over
echo 0. Exit
echo.
set /p opcion="Choose an option (0-5): "

if "%opcion%"=="1" goto bigquery
if "%opcion%"=="2" goto bigtable
if "%opcion%"=="3" goto infra
if "%opcion%"=="4" goto view
if "%opcion%"=="5" goto clean
if "%opcion%"=="0" goto end
goto menu

:bigquery
echo.
echo Running BigQuery simulator...
cd BigQuery_Local
python main.py
cd ..
pause
goto menu

:bigtable
echo.
echo Running BigTable simulator...
cd BigTable_Local
python load_ts_data.py
cd ..
pause
goto menu

:infra
echo.
echo Running Infrastructure simulator...
cd Infrastructure_Local
python main.py
cd ..
pause
goto menu

:view
echo.
echo === Generated files ===
dir /B *.db 2>nul
dir /B Infrastructure_Local\*.json 2>nul
echo.
echo === Data folders ===
dir data /S /B 2>nul
pause
goto menu

:clean
echo.
echo WARNING: This will delete all generated data!
set /p confirmar="Are you sure? (Y/N): "
if /i "%confirmar%"=="Y" (
    del /Q *.db 2>nul
    del /Q BigQuery_Local\*.db 2>nul
    del /Q BigTable_Local\*.db 2>nul
    del /Q Infrastructure_Local\*.json 2>nul
    rmdir /S /Q data 2>nul
    echo Cleanup completed!
) else (
    echo Operation cancelled.
)
pause
goto menu

:end
echo.
echo Goodbye!
exit
