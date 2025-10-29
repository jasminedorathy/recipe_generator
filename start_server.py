#!/usr/bin/env python3
"""
ChefAI Recipe Chatbot - Server Starter
"""

import uvicorn
import sys
import os

def check_dependencies():
    """Check if required packages are installed"""
    required = ['fastapi', 'uvicorn', 'pydantic']
    missing = []
    
    for package in required:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    return missing

def main():
    print("👨‍🍳 ChefAI Recipe Chatbot Server")
    print("=" * 50)
    
    # Check dependencies
    missing = check_dependencies()
    if missing:
        print(f"❌ Missing packages: {', '.join(missing)}")
        print("📦 Please run: pip install -r requirements.txt")
        return
    
    print("✅ All dependencies installed")
    print("🚀 Starting FastAPI server...")
    print("📊 API will be available at: http://localhost:8000")
    print("📚 API docs: http://localhost:8000/docs")
    print("💡 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        uvicorn.run(
            "app.main:app",
            host="0.0.0.0", 
            port=8000,
            reload=True,
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    main()