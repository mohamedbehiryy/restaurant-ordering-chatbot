# Team Responsibilities

## Overview

This document explains the main responsibilities of each team member in the Restaurant Chatbot Project.

The goal is to keep the work clear, balanced, and easy to review. Each member works on a specific part of the project and avoids changing other members' files unless there is a team agreement.

---

## Asser

Asser is responsible for the conversation engine validation and testing.

Main responsibilities:

- Test the restaurant conversation flow.
- Validate dine-in and delivery order paths.
- Add assertion-based tests for the ConversationEngine.
- Check fallback behavior.
- Fix small conversation engine edge cases when needed.
- Document current engine limitations.

Related areas:

- `backend/conversation_engine.py`
- `backend/history_manager.py`
- backend test files
- conversation engine limitation notes

---

## Youssef

Youssef is responsible for the Flask backend and Socket.IO integration.

Main responsibilities:

- Maintain the Flask backend application.
- Handle Socket.IO events.
- Keep the shared event contract stable.
- Create one ConversationEngine per connected client.
- Add and maintain the backend health check route.
- Handle reset and export events from the frontend.

Related areas:

- `backend/app.py`
- `backend/socket_handlers.py`
- backend requirements
- backend event handling

---

## Ecenaz

Ecenaz is responsible for the React frontend and chat user interface.

Main responsibilities:

- Build and maintain the React chat interface.
- Connect the frontend to the backend using Socket.IO.
- Send user messages from the chat input.
- Display user and bot messages.
- Show message timestamps.
- Implement reset and export buttons in the interface.

Related areas:

- `frontend/src/App.jsx`
- `frontend/src/components/`
- `frontend/src/services/socket.js`
- frontend styling and layout

---

## Behiry

Behiry is responsible for documentation and deployment readiness.

Main responsibilities:

- Update the root README.
- Write and maintain the setup manual.
- Document the project architecture.
- Document team responsibilities.
- Prepare Azure deployment notes.
- Keep the project understandable and runnable for the team and final review.

Related areas:

- `README.md`
- `docs/architecture.md`
- `docs/team_responsibilities.md`
- setup manual
- deployment notes

---

## Collaboration Rules

- Each member should work mainly on their assigned area.
- Event names and shared JSON keys should not be changed without informing the team.
- Frontend and backend changes should be tested together before merging.
- No secrets, API keys, Azure credentials, virtual environments, or generated dependency folders should be committed.
- Branches should be reviewed before merging into the main branch.
- Commits should stay visible and should not be squash-merged.