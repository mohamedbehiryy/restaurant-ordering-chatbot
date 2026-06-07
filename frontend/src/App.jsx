import { useEffect, useState } from "react";
import "./App.css";
import ChatWindow from "./components/ChatWindow";
import ChatInput from "./components/ChatInput";
import {
  getBotMessage,
  resetChat,
  exportChat,
  getExportData
} from "./services/socket";

function App() {
  const [messages, setMessages] = useState([]);
  const [statusMessage, setStatusMessage] = useState("");

  useEffect(() => {
    const cleanupBotMessage = getBotMessage((botMessage) => {
      setMessages((oldMessages) => [...oldMessages, botMessage]);
    });

    const cleanupExportData = getExportData((data) => {
      const file = new Blob([JSON.stringify(data, null, 2)], {
        type: "application/json"
      });

      const fileUrl = URL.createObjectURL(file);
      const downloadLink = document.createElement("a");

      downloadLink.href = fileUrl;
      downloadLink.download = "conversation-history.json";
      downloadLink.click();

      URL.revokeObjectURL(fileUrl);
    });

    return () => {
      cleanupBotMessage();
      cleanupExportData();
    };
  }, []);

  function addUserMessage(userMessage) {
    setMessages((oldMessages) => [...oldMessages, userMessage]);
  }

  function handleReset() {
    resetChat();
    setMessages([]);

    setStatusMessage("Conversation reset.");

    setTimeout(() => {
      setStatusMessage("");
    }, 3000);
  }

  function handleExport() {
    exportChat();

    setStatusMessage("Export requested.");

    setTimeout(() => {
      setStatusMessage("");
    }, 3000);
  }

  return (
    <div className="container py-4">
      <h1 className="text-center mb-4">
        Your Restaurant Assistant
      </h1>

      <div className="d-flex justify-content-center gap-2 mb-3">
        <button
          onClick={handleReset}
          className="btn btn-outline-danger"
        >
          Reset
        </button>

        <button
          onClick={handleExport}
          className="btn btn-outline-primary"
        >
          Export
        </button>
      </div>

      {statusMessage && (
        <div className="alert alert-info text-center py-2 status-message">
          {statusMessage}
        </div>
      )}

      <ChatWindow messages={messages} />
      <ChatInput onUserMessage={addUserMessage} />
    </div>
  );
}

export default App;