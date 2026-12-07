"""Run with python app.py. Node.js is not required."""
import os
from suyluan import create_app

app = create_app()

if __name__ == "__main__":
    from waitress import serve
    host = os.environ.get("APP_HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    print(f"SuyLuan: http://{host}:{port}", flush=True)
    serve(app, host=host, port=port, threads=4)
