@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"

if not exist "dist\index.html" (
  echo 未找到 dist\index.html，请先运行 pnpm build 构建站点。
  pause
  exit /b 1
)

where python >nul 2>nul
if errorlevel 1 (
  echo 未找到 Python，请先安装 Python 3，或运行 pnpm preview。
  pause
  exit /b 1
)

python scripts\serve_dist.py
pause
