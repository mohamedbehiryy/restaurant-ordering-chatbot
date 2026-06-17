from flask import request
from flask_socketio import emit
from conversation_engine import ConversationEngine

client_engines = {}


def register_handlers(socketio):

    @socketio.on("connect")
    def handle_connect():
        client_engines[request.sid] = ConversationEngine()
        print(f"Client connected: {request.sid} | active sessions: {len(client_engines)}")
        result = client_engines[request.sid].handle_message("hello")
        emit("bot_message", {
            "sender": result["reply"]["sender"],
            "text": result["reply"]["text"],
            "timestamp": result["reply"]["timestamp"],
            "state": result["state"],
            "order": result["order"]
        })

    @socketio.on("disconnect")
    def handle_disconnect():
        client_engines.pop(request.sid, None)
        print(f"Client disconnected: {request.sid} | active sessions: {len(client_engines)}")

    @socketio.on("user_message")
    def handle_user_message(data):
        engine = client_engines.get(request.sid)
        if engine is None:
            emit("bot_message", {
                "sender": "bot",
                "text": "Session lost. Please refresh the page.",
                "timestamp": "",
                "state": "start",
                "order": {}
            })
            return
        if not isinstance(data, dict):
            return
        user_text = data.get("text", "")
        if not isinstance(user_text, str):
            user_text = ""
        print(f"user_message from {request.sid}: {repr(user_text)}")
        result = engine.handle_message(user_text)
        emit("bot_message", {
            "sender": result["reply"]["sender"],
            "text": result["reply"]["text"],
            "timestamp": result["reply"]["timestamp"],
            "state": result["state"],
            "order": result["order"]
        })

    @socketio.on("reset")
    def handle_reset():
        engine = client_engines.get(request.sid)
        if engine is None:
            emit("bot_message", {
                "sender": "bot",
                "text": "Session lost. Please refresh the page.",
                "timestamp": "",
                "state": "start",
                "order": {}
            })
            return
        engine.reset_conversation()
        print(f"Session reset: {request.sid}")
        result = engine.handle_message("hello")
        emit("bot_message", {
            "sender": result["reply"]["sender"],
            "text": result["reply"]["text"],
            "timestamp": result["reply"]["timestamp"],
            "state": result["state"],
            "order": result["order"]
        })

    @socketio.on("export")
    def handle_export():
        engine = client_engines.get(request.sid)
        if engine is None:
            emit("export_data", {"messages": [], "message_count": 0})
            return
        data = engine.export_history()
        emit("export_data", {
            "messages": data.get("messages", []),
            "message_count": data.get("message_count", 0)
        })
