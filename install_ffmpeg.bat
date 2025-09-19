@echo off
echo 🔧 Installing FFmpeg for audio processing
echo ========================================

echo.
echo 📋 FFmpeg is required for audio recording functionality
echo.

echo 🔍 Checking if Chocolatey is installed...
where choco >nul 2>nul
if %errorlevel% equ 0 (
    echo ✅ Chocolatey found! Installing FFmpeg...
    choco install ffmpeg -y
    echo ✅ FFmpeg installed successfully!
) else (
    echo ❌ Chocolatey not found.
    echo.
    echo 📥 Manual installation required:
    echo 1. Download FFmpeg from: https://ffmpeg.org/download.html
    echo 2. Extract to C:\ffmpeg
    echo 3. Add C:\ffmpeg\bin to your PATH environment variable
    echo.
    echo 💡 Alternative: Install Chocolatey first:
    echo    Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
    echo.
    echo Then run this script again.
)

echo.
echo ✅ Setup completed! You can now use audio recording features.
pause
