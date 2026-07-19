import os

from flask import Flask, jsonify
from flask_socketio import SocketIO
from socket_handlers import register_handlers, client_engines

app = Flask(__name__)
app.config["SECRET_KEY"] = "shubak-secret-key"

ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
    "https://group-ai-chatbot-frontend-behiry263-atfqd3g3bcguhyf3.swedencentral-01.azurewebsites.net",
]

socketio = SocketIO(app, cors_allowed_origins=ALLOWED_ORIGINS, async_mode="threading")

register_handlers(socketio)


@app.route("/health")
def health():
    return jsonify({"status": "ok", "active_sessions": len(client_engines)})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    print(f"Starting Shubak backend on port {port}, debug={debug}")
    socketio.run(app, host="0.0.0.0", port=port, debug=debug)
