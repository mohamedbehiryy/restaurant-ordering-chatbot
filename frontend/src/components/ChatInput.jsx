import { useState } from "react";
import { sendMessage } from "../services/socket";
import formatTimestamp from "../utils/formatTimestamp";

function ChatInput({ onUserMessage }) {
  const [messageText, setMessageText] = useState("");

  function handleSend() {
    if (messageText.trim() === "") {
      return;
    }

    const message = {
      sender: "user",
      text: messageText,
      timestamp: formatTimestamp()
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
    <div className="input-area">
      <input
        type="text"
        placeholder="Type your message..."
        value={messageText}
        onChange={(event) => setMessageText(event.target.value)}
        onKeyDown={handleKeyDown}
        className="message-input"
      />

      <button
        onClick={handleSend}
        className="btn btn-primary"
        disabled={messageText.trim() === ""}
      >
        Send
      </button>
    </div>
  );
}

export default ChatInput;