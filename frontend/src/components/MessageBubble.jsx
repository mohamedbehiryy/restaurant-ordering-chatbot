function MessageBubble(props) {
  const isUser = props.sender === "user";

  return (
    <div
      className={
        isUser
          ? "message-row user-message"
          : "message-row bot-message"
      }
    >
      <div className="message-bubble">
        <strong>{props.sender}</strong>
        <p>{props.text}</p>
        <small>{props.timestamp}</small>
      </div>
    </div>
  );
}

export default MessageBubble;