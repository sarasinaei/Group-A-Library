@echo off
chcp 65001 >nul
echo [1/3] Building LIBRIO.exe with PyInstaller...
py -m PyInstaller --noconfirm --clean LIBRIO.spec
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Build failed!
    pause
    exit /b %ERRORLEVEL%
)

echo [2/3] Checking data folder in dist...
if not exist "dist\data" (
    echo Copying initial data folder to dist...
    xcopy /E /I /Y "data" "dist\data"
) else (
    echo dist\data already exists. Keeping existing user data safe!
)

echo [3/3] Build completed successfully!
echo Executable is ready at: dist\LIBRIO.exe
pause
