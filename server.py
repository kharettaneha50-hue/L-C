"""Entry point for AI Labour Connect web application."""

from http.server import ThreadingHTTPServer

from backend.config import get_config
from backend.db import init_db
from backend.routes import AppHandler


def main() -> None:
    init_db()
    cfg = get_config()
    server = ThreadingHTTPServer((cfg["host"], cfg["port"]), AppHandler)
    print(f"AI Labour Connect running at http://{cfg['host']}:{cfg['port']}")
    print(f"Database: {cfg['database_path']}")
    print(f"Twilio Telephony Connected: {cfg['twilio_configured']}")
    print(f"Voice AI Engine: {cfg['ai_engine']}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down AI Labour Connect...")
        server.server_close()


if __name__ == "__main__":
    main()
