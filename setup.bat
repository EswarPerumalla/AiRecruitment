@echo off
echo 🚀 Setting up AI Recruitment Partner with Phi-3 Mini
echo ================================================

echo.
echo 📦 Creating virtual environment...
python -m venv venv

echo.
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo 📥 Installing Python dependencies...
pip install -r requirements.txt

echo.
echo ✅ Setup completed!
echo.
echo 📋 Next steps:
echo 1. Activate virtual environment: venv\Scripts\activate.bat
echo 2. Start Ollama server: ollama serve
echo 3. Run the app: streamlit run app.py
echo 4. Open browser to: http://localhost:8501
echo.
echo 💡 Tips:
echo - Make sure Ollama is running before starting the app
echo - Ensure Ollama has the model: `ollama pull phi3:mini`
echo - The first response might be slower as the model loads

pause
