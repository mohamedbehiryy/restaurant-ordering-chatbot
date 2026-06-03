import { useEffect, useState } from "react";
import "./App.css";
import ChatWindow from "./components/ChatWindow";
import ChatInput from "./components/ChatInput";
import { getBotMessage, resetChat, exportChat, getExportData } from "./services/socket";

function App() {
  const [messages, setMessages] = useState([]);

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
  }

  function handleExport() {
    exportChat();
  }

  return (
    <div>
      <h1>Your Restaurant Assistant</h1>

      <div>
        <button onClick={handleReset}>Reset</button>
        <button onClick={handleExport}>Export</button>
      </div>

      <ChatWindow messages={messages} />
      <ChatInput onUserMessage={addUserMessage} />
    </div>
  );
}

export default App;
