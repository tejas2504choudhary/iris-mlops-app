@echo off
echo Starting Iris MLOps Project...
cd /d "C:\Users\tejas\.gemini\tmp\system32\iris_mlops_app"
docker-compose up -d --build
echo.
echo ======================================================
echo Project is running!
echo Access the API here: http://localhost:8000/docs
echo Access Grafana here: http://localhost:3000 (admin/admin)
echo ======================================================
echo.
pause
