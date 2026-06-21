import formatTimestamp from "../utils/formatTimestamp";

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
        <p>{props.text}</p>
        <small>{formatTimestamp(props.timestamp)}</small>
      </div>
    </div>
  );
}

export default MessageBubble;