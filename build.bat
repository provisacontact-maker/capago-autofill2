
@echo off
pip install -r requirements.txt
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed capago_autofill_app.py
echo Build finished. Check the dist\ folder.
pause
