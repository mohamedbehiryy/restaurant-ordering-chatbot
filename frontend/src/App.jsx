import { useEffect, useState } from "react";
import "./App.css";
import ChatWindow from "./components/ChatWindow";
import ChatInput from "./components/ChatInput";
import { getBotMessage } from "./services/socket";

function App() {
  const [messages, setMessages] = useState([]);

  useEffect(() => {
    getBotMessage((botMessage) => {
      setMessages((oldMessages) => [...oldMessages, botMessage]);
    });
  }, []);

  function addUserMessage(userMessage) {
    setMessages((oldMessages) => [...oldMessages, userMessage]);
  }

  return (
    <div>
      <h1>Your Restaurant Assistant</h1>
      <ChatWindow messages={messages} />
      <ChatInput onUserMessage={addUserMessage} />
    </div>
  );
}

export default App;