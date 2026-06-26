# Architecture

## Overview

This project is a restaurant chatbot web application. The user interacts with a React frontend, and the frontend communicates with a Flask backend through Socket.IO.

The backend does not use one shared chatbot for all users. Instead, every connected browser client gets its own `ConversationEngine` instance. This keeps each user's order and conversation state separate.

The conversation logic is handled inside the backend by a Python state machine. The engine manages the current dialogue step, remembers the order information, handles fallback behavior, and stores the conversation history through the `HistoryManager`.

---

## High-Level Architecture

```text
React Frontend (localhost:5173)
        |
        | Socket.IO events
        v
Flask-SocketIO Backend (localhost:5000)
        |
        | One ConversationEngine per connected client
        v
ConversationEngine
        |
        | Stores and exports messages
        v
HistoryManager
```

## Socket.IO Event Contract

Frontend emits:
- user_message
- reset
- export

Backend emits:
- bot_message
- export_data

Each message should contain:
- sender
- text
- timestamp

Bot responses can also include order or state information when needed.

## Notes

The frontend should only display messages and controls. The backend handles transport. The conversation engine handles the business logic.
