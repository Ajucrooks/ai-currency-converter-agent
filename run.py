
import uvicorn
import webbrowser
import threading

def open_browser():
    webbrowser.open("http://127.0.0.1:8000/")

if __name__ == "__main__":
    # Open browser shortly after starting the server
    threading.Timer(2, open_browser).start()

    # Start FastAPI server
    uvicorn.run(
        "app:app",
        host="127.0.0.1",
        port=8000,
        reload=False
    )
