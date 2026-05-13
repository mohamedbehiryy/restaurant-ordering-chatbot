import MessageBubble from './MessageBubble'

function ChatWindow() {
  return (
    <div>
      <MessageBubble
      sender="Bot"
      text="Hello! I am your restaurant chatbot assistant."
      timestamp="17.30"
    />

      <MessageBubble
      sender="Bot"
      text="How can I help you today?"
      timestamp="17.31"
    />
    
    </div>
  )
}

export default ChatWindow