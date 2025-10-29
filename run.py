#!/usr/bin/env python3
"""
ChefAI Recipe Chatbot - Main Runner
"""

import uvicorn
import subprocess
import sys
import time
import webbrowser
from threading import Thread

def start_fastapi_server():
    """Start the FastAPI server as a separate process"""
    print("🚀 Starting FastAPI server...")
    subprocess.Popen([
        sys.executable, "-m", "uvicorn", "main:app",
        "--host", "0.0.0.0",
        "--port", "8000",
        "--reload",
        "--log-level", "info"
    ])


def start_streamlit_app():
    """Start the Streamlit app"""
    # Wait a bit for FastAPI to start
    time.sleep(3)
    print("🌐 Starting Streamlit interface...")
    subprocess.run([
        sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
        "--server.port", "8501",
        "--server.address", "localhost"
    ])

def main():
    """Main function to start both servers"""
    print("""
    👨‍🍳 ChefAI Recipe Chatbot Starting...
    ===================================
    This will start:
    - FastAPI Backend (http://localhost:8000)
    - Streamlit Frontend (http://localhost:8501)
    """)
    
    # Start FastAPI in a separate thread
    fastapi_thread = Thread(target=start_fastapi_server, daemon=True)
    fastapi_thread.start()
    
    # Wait a moment for FastAPI to initialize
    time.sleep(5)
    
    # Start Streamlit
    start_streamlit_app()

if __name__ == "__main__":
    main()