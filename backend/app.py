from flask import Flask
from flask_socketio import SocketIO
from socket_handlers import register_handlers

app = Flask(__name__)
app.config["SECRET_KEY"] = "shubak-secret-key"

socketio = SocketIO(app, cors_allowed_origins="*")

register_handlers(socketio)

if __name__ == "__main__":
    socketio.run(app, debug=True, port=5000)
