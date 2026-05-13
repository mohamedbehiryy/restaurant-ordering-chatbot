function MessageBubble(props) {
  return (
    <div className="message-bubble">
      <strong>{props.sender}</strong>
      <p>{props.text}</p>
      <small>{props.timestamp}</small>
    </div>
  )
}

export default MessageBubble