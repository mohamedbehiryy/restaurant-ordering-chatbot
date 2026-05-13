function MessageBubble(props) {
  return (
    <div className="message-bubble">
      <p>{props.text}</p>
      <small>{props.timestamp}</small>
    </div>
  )
}

export default MessageBubble