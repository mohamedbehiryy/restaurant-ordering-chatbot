import './App.css'
import ChatWindow from './components/ChatWindow'
import ChatInput from './components/ChatInput'

function App() {
  return (
    <div>
      <h1>This is an AI Chatbot</h1>
      <ChatWindow />
      <ChatInput />
    </div>
  )
}

export default App