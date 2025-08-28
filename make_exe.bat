
@echo off
REM Build a single-file, windowed executable of the Tkinter app
pyinstaller --onefile --windowed tkinter_game.py
echo.
echo Build complete. Check the dist\ folder for tkinter_game.exe
pause
