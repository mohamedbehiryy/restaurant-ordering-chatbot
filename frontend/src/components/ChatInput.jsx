import { useState } from "react";
import { sendMessage } from "../services/socket";

function ChatInput({ onUserMessage }) {
  const [messageText, setMessageText] = useState("");

  function handleSend() {
    if (messageText.trim() === "") {
      return;
    }

    const message = {
      sender: "user",
      text: messageText,
      timestamp: new Date().toLocaleTimeString()
    };

    sendMessage(message);
    onUserMessage(message);
    setMessageText("");
  }

  function handleKeyDown(event) {
    if (event.key === "Enter") {
      handleSend();
    }
  }

  return (
    <div>
      <input
        type="text"
        placeholder="Type your message..."
        value={messageText}
        onChange={(event) => setMessageText(event.target.value)}
        onKeyDown={handleKeyDown}
      />
      <button onClick={handleSend}>Send</button>
    </div>
  );
}

export default ChatInput;