"""
SakaKeja Application Launcher
Run this script to start the complete Python backend and serve the frontend:
    python run.py
"""
import sys
import webbrowser
from pathlib import Path

# Add project root to path
root_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(root_dir))

from backend.config import Config
from backend.db.connection import DatabaseConnection

def check_database():
    print("=" * 65)
    print("      SAKAKEJA — STUDENT ACCOMMODATION MANAGEMENT SYSTEM      ")
    print("=" * 65)
    print("\n[*] Checking MySQL database connection...")
    try:
        if DatabaseConnection.test_connection():
            print(f"[+] MySQL Database '{Config.DB_NAME}' connected successfully at {Config.DB_HOST}:{Config.DB_PORT}!")
        else:
            print("[-] Unable to connect to MySQL. Please check .env credentials.")
            sys.exit(1)
    except Exception as e:
        print(f"[-] Database Error: {e}")
        print("    Ensure MySQL service is running and credentials in .env are correct.")
        sys.exit(1)

def main():
    check_database()
    print("\n[*] Starting Python FastAPI backend...")
    print(f"    - REST API Base:  http://localhost:{Config.SERVER_PORT}/api")
    print(f"    - API Docs:       http://localhost:{Config.SERVER_PORT}/docs")
    print(f"    - Web Frontend:   http://localhost:{Config.SERVER_PORT}/static/index.html")
    print("\n[+] System ready! Opening browser...")
    print("=" * 65)
    print("Press CTRL+C to stop the server.\n")

    try:
        import uvicorn
        # Open browser automatically after launch
        webbrowser.open(f"http://localhost:{Config.SERVER_PORT}/static/index.html")
        uvicorn.run("backend.main:app", host=Config.SERVER_HOST, port=Config.SERVER_PORT, reload=False)
    except KeyboardInterrupt:
        print("\n[*] SakaKeja server stopped cleanly.")
    finally:
        DatabaseConnection.close()

if __name__ == "__main__":
    main()
