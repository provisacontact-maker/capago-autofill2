
Capago Autofill — Desktop App (package)

Included files:
- capago_autofill_app.py   -> launcher that imports app_src.main()
- app_src.py               -> full application source (minimal GUI + DB). Selenium parts are included in canvas version.
- requirements.txt         -> pip requirements for Selenium build
- build.bat                -> Windows batch script to create a single .exe using PyInstaller
- README.md                -> this file

How to create a Windows executable:
1) Install Python 3.10+ and add to PATH.
2) Open PowerShell or cmd in this folder.
3) Run: build.bat
4) The .exe will be in dist\ after PyInstaller finishes.

Notes:
- If you want the full Selenium automation, ensure 'app_src.py' contains the CapagoAutofill class (with webdriver-manager) and that Chrome is installed.
- Review FIELD_MAP labels in app_src.py to match the current Capago site.
