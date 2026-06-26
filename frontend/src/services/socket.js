import { io } from "socket.io-client";

const backendUrl = import.meta.env.VITE_BACKEND_URL || "http://localhost:5000";

const socket = io(backendUrl);

function sendMessage(message) {
  socket.emit("user_message", message);
}

function getBotMessage(callback) {
  socket.on("bot_message", callback);
  return () => socket.off("bot_message", callback);
}

function resetChat() {
  socket.emit("reset");
}

function exportChat() {
  socket.emit("export");
}

function getExportData(callback) {
  socket.on("export_data", callback);
  return () => socket.off("export_data", callback);
}

export {
  socket,
  sendMessage,
  getBotMessage,
  resetChat,
  exportChat,
  getExportData
};
