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

function removeBotMessageListener() {
  socket.off("bot_message");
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

function removeExportListener() {
  socket.off("export_data");
}

function disconnectSocket() {
  socket.disconnect();
}

export {
  socket,
  sendMessage,
  getBotMessage,
  removeBotMessageListener,
  resetChat,
  exportChat,
  getExportData,
  removeExportListener,
  disconnectSocket
};