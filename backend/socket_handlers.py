from flask_socketio import emit
from conversation_engine import ConversationEngine

engine = ConversationEngine()


def register_handlers(socketio):

    @socketio.on("connect")
    def handle_connect():
        result = engine.handle_message("hello")
        emit("bot_message", result["reply"])

    @socketio.on("user_message")
    def handle_user_message(data):
        user_text = data.get("text", "")
        result = engine.handle_message(user_text)
        emit("bot_message", result["reply"])

    @socketio.on("reset")
    def handle_reset():
        engine.reset_conversation()
        result = engine.handle_message("hello")
        emit("bot_message", result["reply"])

    @socketio.on("export")
    def handle_export():
        emit("export_data", engine.export_history())
