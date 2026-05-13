import MessageBubble from './MessageBubble'

function ChatWindow() {
  return (
    <div>
      <MessageBubble text="Hello! I am your restaurant chatbot assistant." timestamp="17.30"/>
      <MessageBubble text="How can I help you today?" timestamp="17.31"/>
    </div>
  )
}

export default ChatWindow