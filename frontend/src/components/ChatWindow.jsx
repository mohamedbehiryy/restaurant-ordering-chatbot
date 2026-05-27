import MessageBubble from "./MessageBubble";

function ChatWindow({ messages }) {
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