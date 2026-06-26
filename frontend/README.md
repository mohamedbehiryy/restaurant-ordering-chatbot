# Shubak Frontend

This folder contains the Vite + React frontend for the Shubak restaurant chatbot.

## Setup

```powershell
npm install
npm run dev
```

The local frontend usually runs at:

```text
http://localhost:5173
```

## Backend URL

The Socket.IO backend URL is read from:

```text
VITE_BACKEND_URL
```

For local development, the frontend falls back to:

```text
http://localhost:5000
```

For deployment, set `VITE_BACKEND_URL` to the public backend URL before building or serving the frontend.

## Checks

```powershell
npm run lint
npm run build
```
