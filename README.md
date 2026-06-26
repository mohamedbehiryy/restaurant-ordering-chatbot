# Restaurant Chatbot Project

## Project Summary
This project is a restaurant chatbot web application. The user can chat with the bot, place an order, reset the conversation, and export the conversation history as a JSON file.

The project uses React for the frontend and Flask with Socket.IO for the backend. The conversation logic is handled by a separate conversation engine.

## Team Roles
- Asser: conversation engine validation, tests, and small edge-case fixes.
- Youssef: Flask backend, Socket.IO events, client sessions, and export handling.
- Ecenaz: React frontend, chat interface, message rendering, reset button, and export button.
- Behiry: README, setup manual, architecture documentation, team responsibilities, and deployment notes.

## Current Status

The backend and frontend are connected and working locally. The React frontend communicates with the Flask-SocketIO backend, and the chatbot supports the restaurant order flow, timestamps, reset, and JSON export. Week 4 focuses on final testing, documentation review, Azure deployment, and submission readiness.


## Main Features
- Send user messages from the browser.
- Receive bot replies from the backend.
- Display message timestamps.
- Reset the conversation.
- Export the current conversation history as a JSON file.
- Keep the frontend, backend, and conversation engine separated.

## Backend Setup
1. Open a terminal in the backend folder.
2. Create and activate a Python virtual environment.
3. Install the required Python packages.
4. Run the Flask backend.

Example commands:
cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python app.py

## Frontend Setup
1. Open a second terminal in the frontend folder.
2. Install the frontend dependencies.
3. Start the React development server.

Example commands:
cd frontend
npm install
npm run dev

## How to Run Locally
Run the backend first, then run the frontend in a second terminal. Open the frontend URL in the browser and test the chat flow.

## Notes
Azure deployment will be prepared after the local frontend and backend integration works correctly. No secrets, API keys, Azure credentials, virtual environments, or node_modules folders should be committed to the repository.
