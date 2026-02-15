@echo off

chcp 65001 >nul

REM pygame 설치 여부 확인 후 없으면 설치
python -m pip show pygame >nul 2>&1
IF ERRORLEVEL 1 (
    echo pygame 라이브러리를 설치합니다...
    python -m pip install pygame
)

:TOP
python breakout.py
pause
goto TOP