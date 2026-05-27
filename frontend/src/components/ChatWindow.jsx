import MessageBubble from "./MessageBubble";

function ChatWindow({ messages }) {
  if (messages.length === 0) {
    return (
      <div>
        <p>No messages yet. Type something to start.</p>
      </div>
    );
  }

  return (
    <div>
      {messages.map((message, index) => (
        <MessageBubble
          key={index}
          sender={message.sender}
          text={message.text}
          timestamp={message.timestamp}
        />
      ))}
    </div>
  );
}

export default ChatWindow;